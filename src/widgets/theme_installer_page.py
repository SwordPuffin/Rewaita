# theme_installer_page.py
#
# Copyright 2026 Nathan Perlman
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

import gi, os, json, shutil, tempfile, urllib.request
from threading import Thread
from concurrent.futures import ThreadPoolExecutor
from types import SimpleNamespace
from gi.repository import Adw, GLib, Gtk, Gio

from .theme_page import load_colors_from_css, create_color_thumbnail_button
from .utils import add_new_theme_button

GITHUB_REPO = "SwordPuffin/Rewaita-Color-Palettes"
RELEASE_TAG = "latest"

PAGE_SIZE = 24      # themes downloaded per batch
PREFETCH_PX = 400   # start the next batch this many pixels before the bottom
BACKUP_PATH = os.path.join(GLib.get_user_data_dir(), "theme-installer", "themes.zip") # backup if no wifi

HEADERS = {
    "User-Agent": "theme-installer",
    "Accept": "application/vnd.github+json",
}

def http_get(url, headers=None):
    req = urllib.request.Request(url, headers=headers or HEADERS)
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read()

def get_release_archive_url():
    if(RELEASE_TAG == "latest"):
        api = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
    else:
        api = f"https://api.github.com/repos/{GITHUB_REPO}/releases/tags/{RELEASE_TAG}"
    release = json.loads(http_get(api))

    for asset in release.get("assets", []):
        if(asset["name"].endswith(".zip")):
            return asset["browser_download_url"]

    return release["zipball_url"]

def extract_css(data):
    files = {}
    with tempfile.TemporaryDirectory() as tmp:
        archive_path = os.path.join(tmp, "release.zip")
        out_dir = os.path.join(tmp, "out")
        with open(archive_path, "wb") as f:
            f.write(data)

        shutil.unpack_archive(archive_path, out_dir, "zip")

        for root, _dirs, names in os.walk(out_dir):
            for n in names:
                if(n.endswith(".css")):
                    full = os.path.join(root, n)
                    rel = os.path.relpath(full, out_dir).replace(os.sep, "/")
                    with open(full, "rb") as f:
                        files[rel] = f.read()
    return files

def build_index(files):
    index = {"dark": [], "light": []}
    for file_name in files:
        parts = file_name.split("/")
        if(any(p.startswith(".") or p == "__MACOSX" for p in parts)):
            continue
        folder = next((i for i, p in enumerate(parts[:-1]) if p.lower() in ("dark", "light")), None)
        if(folder is None):
            continue
        variant = parts[folder].lower()
        name = "/".join(parts[folder + 1:]).removesuffix(".css")
        index[variant].append((name, file_name))
    for entries in index.values():
        entries.sort(key=lambda e: e[0].lower())
    return index

def save_backup(data):
    tmp_path = BACKUP_PATH + ".tmp"
    try:
        os.makedirs(os.path.dirname(BACKUP_PATH), exist_ok=True)
        with open(tmp_path, "wb") as f:
            f.write(data)
        os.replace(tmp_path, BACKUP_PATH)
    except OSError as err:
        print(f"Couldn't save theme backup: {err}")

def load_themes():
    try:
        url = get_release_archive_url()
        data = http_get(url, headers={"User-Agent": HEADERS["User-Agent"]})
        files = extract_css(data)
        if(not any(build_index(files).values())):
            raise ValueError("Release contains no themes")
    except Exception as err:
        print(f"Failed loading themes from server: {err}")
        try:
            with open(BACKUP_PATH, "rb") as f:
                return extract_css(f.read())
        except Exception as backup_err:
            print(f"Failed loading theme backup: {backup_err}")
            raise err   # shows the network error
    save_backup(data)
    return files

class ThemeInstallerPage(Gtk.Box):
    def __init__(self, parent, window):
        super().__init__(orientation=Gtk.Orientation.VERTICAL)
        self.example_text = parent.example_text
        self.dark_flowbox = window.dark_flowbox
        self.light_flowbox = window.light_flowbox
        self.on_theme_button_clicked = window.on_theme_button_clicked
        self.themes = window.themes

        self.search_text = ""
        self.cache = {}
        self.archive = {}
        self.loading_index = False
        self.pool = ThreadPoolExecutor(max_workers=8)

        self.stack = Adw.ViewStack()
        self.tabs = {}
        self.theme_pages = {}
        for key, title, icon in (("dark", "Dark", "dark-symbolic"), ("light", "Light", "light-symbolic")):
            page_widget, tab = self.build_theme_page(key)
            self.tabs[key] = tab
            self.theme_pages[key] = self.stack.add_titled_with_icon(page_widget, key, title, icon)

        switcher = Adw.ViewSwitcher(stack=self.stack, policy=Adw.ViewSwitcherPolicy.WIDE, valign=Gtk.Align.CENTER)
        self.search_entry = Gtk.SearchEntry(placeholder_text=_("Search"), hexpand=True)
        self.search_entry.connect("search-changed", self.on_search_changed)
        self.spinner = window.spinner

        controls = Gtk.Box(spacing=12, margin_top=6, margin_bottom=6, margin_start=12, margin_end=12)
        controls.append(self.search_entry)
        controls.append(switcher)

        self.error_page = Adw.StatusPage(
            icon_name="network-server-symbolic",
            title=_("Couldn't Load Themes")
        )
        retry = Gtk.Button(label=_("Try Again"), halign=Gtk.Align.CENTER)
        retry.add_css_class("pill")
        retry.add_css_class("suggested-action")
        retry.connect("clicked", lambda _b: self.load())
        self.error_page.set_child(retry)

        self.state = Gtk.Stack(vexpand=True)
        self.state.add_named(self.stack, "content")
        self.state.add_named(self.error_page, "error")

        self.append(Adw.Clamp(maximum_size=800, child=controls))
        self.append(self.state)

        self.load()

    def build_theme_page(self, key):
        flowbox = Gtk.FlowBox(
            valign=Gtk.Align.START, max_children_per_line=4,
            column_spacing=16, row_spacing=16, margin_top=8, margin_bottom=16, margin_start=16,
            margin_end=16, homogeneous=True, selection_mode=Gtk.SelectionMode.NONE
        )

        scrolled = Gtk.ScrolledWindow(vexpand=True, child=Adw.Clamp(maximum_size=900, child=flowbox))
        scrolled.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)

        overlay = Gtk.Overlay(child=scrolled)
        placeholder = Adw.StatusPage(
            icon_name="system-search-symbolic",
            title=_("No Themes Found"),
            description=_("Try Something Else"),
            visible=False,
            can_target=False
        )
        overlay.add_overlay(placeholder)

        tab = SimpleNamespace(
            box=flowbox, scrolled=scrolled, placeholder=placeholder,
            index=[],      # every theme in this variant: (name, archive path)
            matches=[],    # the subset matching the current search
            cursor=0,      # how many of `matches` have been requested so far
            gen=0,         # bumped on every reset so stale downloads are ignored
            loading=False,
        )

        vadj = scrolled.get_vadjustment()
        vadj.connect("value-changed", self.on_scroll, key)
        vadj.connect("changed", self.on_scroll, key)
        return overlay, tab

    def refresh(self, button):
        path = os.path.join(GLib.get_user_data_dir(), "themes", variant, name + ".css")
        installed = os.path.exists(path)
        install.set_icon_name("adw-entry-apply" if installed else "folder-download-symbolic")
        install.set_css_classes(["circular", "success" if installed else "suggested-action"])

    def make_card(self, colors, name, variant, css_text):
        card = Gtk.Overlay()
        card.theme = name

        thumb = create_color_thumbnail_button(colors, name, self.example_text)
        card.set_child(thumb)

        install = Gtk.Button(
            margin_end=8, margin_bottom=8,
            halign=Gtk.Align.END, valign=Gtk.Align.END
        )
        card.add_overlay(install)

        def refresh(*_args):
            path = os.path.join(GLib.get_user_data_dir(), "themes", variant, name + ".css")
            installed = os.path.exists(path)
            install.set_icon_name("adw-entry-apply" if installed else "folder-download-symbolic")
            install.set_css_classes(["circular", "success" if installed else "suggested-action"])
            install.set_can_target(not installed)

        refresh()
        card.connect("map", refresh)

        install.connect("clicked", lambda b: self.on_install_clicked(install, name, variant, css_text))
        return card

    def load(self):
        self.loading_index = True
        self.state.set_visible_child_name("content")
        self.cache = {}
        self.archive = {}
        for key, tab in self.tabs.items():
            tab.index = []
            self.reset_tab(key)
        self.update_spinner()
        Thread(target=self.fetch_index, daemon=True).start()

    def fetch_index(self):
        try:
            files = load_themes()
        except Exception as err:
            GLib.idle_add(self.show_error, str(err))
            return
        GLib.idle_add(self.on_index_ready, files)

    def on_index_ready(self, files):
        self.loading_index = False
        self.archive = files
        index = build_index(files)
        if(not any(index.values())):
            self.show_error(_("No themes could be loaded"))
            return GLib.SOURCE_REMOVE

        for key, tab in self.tabs.items():
            tab.index = index[key]
        if(not index["dark"] and index["light"]):
            self.stack.set_visible_child_name("light")
        for key in self.tabs:
            self.reset_tab(key)
        return GLib.SOURCE_REMOVE

    def reset_tab(self, key):
        tab = self.tabs[key]
        tab.gen += 1
        tab.loading = False
        tab.cursor = 0
        tab.matches = [e for e in tab.index if self.search_text in e[0].lower()]
        tab.box.remove_all()
        tab.scrolled.get_vadjustment().set_value(0)
        self.theme_pages[key].set_badge_number(len(tab.matches))
        tab.placeholder.set_visible(bool(tab.index) and not tab.matches)
        self.load_next_page(key)
        self.update_spinner()

    def on_scroll(self, adj, key):
        page = adj.get_page_size()
        if(page > 0 and adj.get_value() + page >= adj.get_upper() - PREFETCH_PX):
            self.load_next_page(key)

    def load_next_page(self, key):
        tab = self.tabs[key]
        if(tab.loading or tab.cursor >= len(tab.matches)):
            return
        batch = tab.matches[tab.cursor:tab.cursor + PAGE_SIZE]
        tab.cursor += len(batch)
        tab.loading = True
        self.update_spinner()
        Thread(target=self.fetch_page, args=(key, tab.gen, batch), daemon=True).start()

    def fetch_page(self, key, gen, batch):
        results = list(self.pool.map(lambda e: self.fetch_one(key, gen, e), batch))
        GLib.idle_add(self.add_page, key, gen, [r for r in results if r])

    def fetch_one(self, key, gen, entry):
        name, file_name = entry
        if(self.tabs[key].gen != gen):
            return None

        if(file_name not in self.cache):
            self.cache[file_name] = self.parse_theme(file_name)
        hit = self.cache[file_name]
        return None if hit is None else (name, *hit)

    def parse_theme(self, file_name):
        css_bytes = self.archive.get(file_name)
        if(css_bytes is None):
            return None

        with tempfile.NamedTemporaryFile(delete=False, suffix=".css") as tmp:
            tmp.write(css_bytes)
            temp_path = tmp.name
        try:
            colors = load_colors_from_css(temp_path)
        except Exception as err:
            print(f"Skipping {file_name}: {err}")
            return None
        finally:
            os.unlink(temp_path)
        return colors, css_bytes.decode("utf-8", "replace")

    def add_page(self, key, gen, results):
        tab = self.tabs[key]
        if(gen != tab.gen):
            return GLib.SOURCE_REMOVE

        for name, colors, css_text in results:
            tab.box.append(self.make_card(colors, name, key, css_text))
        tab.loading = False
        self.update_spinner()

        if(not results):
            self.load_next_page(key)
        return GLib.SOURCE_REMOVE

    def update_spinner(self):
        busy = self.loading_index or any(t.loading for t in self.tabs.values())
        self.spinner.set_spinning(busy)

    def show_error(self, message):
        self.loading_index = False
        self.update_spinner()
        self.error_page.set_description(message)
        self.state.set_visible_child_name("error")
        return GLib.SOURCE_REMOVE

    def on_search_changed(self, entry):
        self.search_text = entry.get_text().strip().lower()
        for key in self.tabs:
            self.reset_tab(key)

    def on_install_clicked(self, button, name, variant, css_text):
        file = os.path.join(GLib.get_user_data_dir(), "themes", variant.lower(), name + ".css")
        flowbox = self.dark_flowbox if variant == "dark" else self.light_flowbox

        if(not os.path.exists(file)):
            with open(file, "w") as f:
                f.write(css_text)
            add_new_theme_button(file, flowbox, self.on_theme_button_clicked, variant)
            button.set_icon_name("adw-entry-apply")
            button.set_css_classes(["circular", "success"])
            button.set_can_target(False)
        else:
            child = flowbox.get_first_child()
            while(child is not None):
                nxt = child.get_next_sibling()
                if(getattr(child.get_first_child(), "theme", None) == name + ".css"):
                    flowbox.remove(child)
                    break
                child = nxt
            os.remove(file)
            button.set_icon_name("folder-download-symbolic")
            button.set_css_classes(["circular", "suggested-action"])

