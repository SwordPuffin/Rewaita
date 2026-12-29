# utils.py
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

import gi, os,  shutil
from gi.repository import Gtk, Gdk, Gio, GLib, Xdp, Adw
from .css_templates import no_pill_css, accent_tab_css_gs
from .firefox_gnome_theme import FirefoxGnomeThemePlugin
from .loading_dialog import LoadingDialog
from .preferences import Preferences

settings = Xdp.Portal().get_settings()
css_provider = Gtk.CssProvider()
firefox_theme_plugin = FirefoxGnomeThemePlugin()
dir = os.path.dirname(os.path.abspath(__file__))
gtk3_config_dir = os.path.join(os.path.expanduser("~/.config"), "gtk-3.0")
gtk4_config_dir = os.path.join(os.path.expanduser("~/.config"), "gtk-4.0")

def create_companion_file(main_file, companion_content):
    directory = os.path.dirname(main_file) or "."
    base, ext = os.path.splitext(main_file)

    persistent_file = f"{base}-persistant{ext}"
    persistent_name = os.path.basename(persistent_file)
    generated_file = os.path.join(directory, "rewaita.css")
    generated_name = os.path.basename(generated_file)

    os.makedirs(directory, exist_ok=True)

    if(not os.path.exists(persistent_file)):
        with open(persistent_file, "w") as f:
            f.write(
                "/* Your persistent customizations go here.\n"
                "This file is imported by the generated stylesheet and is never overwritten. */\n"
            )

    with open(generated_file, "w") as f:
        f.write(f"{companion_content.rstrip()}\n")

    with open(main_file, "w") as f:
        f.write(
            f'@import url("{generated_name}");\n'
            f'@import url("{persistent_name}");\n'
        )

def get_accent_color(palette, win):
    accent_map = {
        "'blue'": "blue-1", "'teal'": "blue-2", "'green'": "green-1", "'yellow'": "yellow-1",
        "'orange'": "orange-1", "'red'": "red-1", "'pink'": "purple-1", "'purple'": "purple-2", "'slate'": "dark-1"
    }

    if(win.accent_fg == 3 or win.pref == 1 and win.accent_fg == 1 or win.pref in [0, 2] and win.accent_fg == 2):
        accent_fg = "#EEEEEE"
    else:
        accent_fg = "#222222"

    if("GNOME" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
        accent = settings.read_value("org.gnome.desktop.interface", "accent-color")
        return_val = str(accent)
    else:
        return_val = win.accent

    try:
        return (palette[accent_map[return_val]], accent_fg)
    except:
        return (f"var(--{return_val})", accent_fg)

def add_css_provider(css, accent_colors):
    Gtk.StyleContext.remove_provider_for_display(Gdk.Display.get_default(), css_provider)
    if(accent_colors is not None):
        css += f"\n:root {{ --accent-bg-color: {accent_colors[0]};\n--accent-fg-color: {accent_colors[1]};\n}}"
    css_provider.load_from_data(f"""
        {css}
    """.encode())
    Gtk.StyleContext.add_provider_for_display(
        Gdk.Display.get_default(), css_provider, Gtk.STYLE_PROVIDER_PRIORITY_USER
    )

def rgb_to_hex(rgb):
    r, g, b = (int(round(max(0, min(255, c)))) for c in rgb)
    return f"#{r:02x}{g:02x}{b:02x}"
    
def hex_to_rgb(hex_color):
    if(hex_color.startswith("rgba")):
        return tuple(int(x.strip()) for x in hex_color.strip("rgba()").split(",")[:3])
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def hot_reload():
    schema_id = "org.gnome.desktop.a11y.interface"
    source = Gio.SettingsSchemaSource.get_default()

    if(source is None or source.lookup(schema_id, True) is None):
        return # Hot reload is not available

    s = Gio.Settings.new(schema_id)
    high_contrast = s.get_boolean("high-contrast")
    s.set_boolean("high-contrast", not high_contrast)
    Gio.Settings.sync()
    s.set_boolean("high-contrast", high_contrast)
    Gio.Settings.sync()

def parse_gtk_theme(colors, window_control, reset_gnome, reset_cinnamon):
    gnome_theme_file = os.path.join(dir, "gnome-shell-template.css")
    cinnamon_theme_file = os.path.join(dir, "cinnamon-template.css")
    gnome_shell_css = open(gnome_theme_file).read()
    cinnamon_css = open(cinnamon_theme_file).read()
    gtk3_template_file = open(os.path.join(dir, "gtk3-template.css")).read()
    gedit_template_file = open(os.path.join(dir, "gedit-template.xml")).read()

    prefs = Preferences()
    all_prefs = prefs.get_all()

    gtksourceview_path = os.path.join(GLib.getenv("HOME"), ".local", "share", "gtksourceview-5", "styles")
    os.makedirs(gtksourceview_path, exist_ok=True)
    with open(os.path.join(gtksourceview_path, "rewaita.xml"), "w") as f:
        f.write(gedit_template_file.format(**colors))

    if(all_prefs["window_borders"]):
        colors["border-color"] = colors["accent-color"]
    else:
        colors["border-color"] = colors["window-bg-color"]

    colors["overview-bg-color"] = colors["window-bg-color"] # overview_bg_color must be opaque
    if(all_prefs["transparency"]):
        for color_to_replace in ["window-bg-color", "headerbar-bg-color", "card-bg-color"]:
            rgb = hex_to_rgb(colors[color_to_replace])
            colors[color_to_replace] = f"rgba({rgb[0]}, {rgb[1]}, {rgb[2]}, 0.82)"
        gtk3_template_file += ".background:not(.nautilus-desktop):not(.desktopwindow) { opacity: 0.95; }"

    if(all_prefs["light_text"]):
        colors["search-fg-color"] = "white"
    else:
        colors["search-fg-color"] = colors["window-fg-color"]

    if(all_prefs["accent_tabs"]):
        gnome_shell_css += accent_tab_css_gs

    if(all_prefs["modify_panel_background"]):
        colors["panel-bg-color"] = all_prefs["panel_bg_color"]
    else:
        colors["panel-bg-color"] = colors["window-bg-color"]
    colors["panel-fg-color"] = colors["window-fg-color"]

    if(all_prefs["firefox_theme"]):
        firefox_theme_plugin.variables = colors
        firefox_theme_plugin.window_controls = all_prefs["window_controls"]
        firefox_theme_plugin.apply()
    else:
        firefox_theme_plugin.reset()

    items_to_replace = ["window-bg-color", "window-fg-color", "card-bg-color", "headerbar-bg-color",
                        "accent-color", "border-color", "red-1", "panel-bg-color", "panel-fg-color",
                        "panel-button-bg-color", "overview-bg-color", "search-fg-color", "accent-fg-color"]

    if(all_prefs["modify_gtk3_theme"]):
        for color in colors.keys():
            gtk3_template_file = gtk3_template_file.replace(f"@{color}", colors[color])

        if(window_control != "default"):
            window_control_file = os.path.join(dir, "window-controls", "gtk3", window_control + ".css")
            with open(window_control_file, "r") as wcf:
                gtk3_template_file += wcf.read()

        if(all_prefs["sharp_corners"]):
            gtk3_template_file += f"\n\n* {{border-radius: 0px;}}\n\n"

        gtk3_theme_file = os.path.join(GLib.getenv("HOME"), ".config", "gtk-3.0", "gtk.css")
        create_companion_file(gtk3_theme_file, gtk3_template_file)

    card_rgb = hex_to_rgb(colors["card-bg-color"])
    window_fg_rgb = hex_to_rgb(colors["window-fg-color"])
    colors["headerbar-bg-color"] = f"rgba({int((card_rgb[0] + window_fg_rgb[0]) / 2)}, {int((card_rgb[1] + window_fg_rgb[1]) / 2)}, {int((card_rgb[2] + window_fg_rgb[2]) / 2)}, 0.2)"
    colors["panel-button-bg-color"] = f"rgba({window_fg_rgb[0]}, {window_fg_rgb[1]}, {window_fg_rgb[2]}, 0.13)"

    if(all_prefs["modify_gnome_shell"] and "GNOME" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
        for item in items_to_replace:
            gnome_shell_css = gnome_shell_css.replace(f"@{item}", colors[item])

        gnome_shell_theme_dir = os.path.join(GLib.getenv("HOME"), ".local", "share", "themes", "rewaita", "gnome-shell")
        os.makedirs(gnome_shell_theme_dir, exist_ok=True)
        g_file = shutil.copyfile(gnome_theme_file, os.path.join(gnome_shell_theme_dir, "gnome-shell.css"))

        if(all_prefs["sharp_corners"]):
            gnome_shell_css += f"\n\n* {{border-radius: 0px !important;}}"

        if(all_prefs["no_pills"]):
            gnome_shell_css += no_pill_css

        with open(g_file, "w") as f:
            f.write(gnome_shell_css)

        reset_gnome()

    if(all_prefs["modify_cinnamon_shell"] and "Cinnamon" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
        cinnamon_theme_dir = os.path.join(GLib.getenv("HOME"), ".local", "share", "themes", "rewaita", "cinnamon")
        os.makedirs(cinnamon_theme_dir, exist_ok=True)
        c_file = shutil.copyfile(cinnamon_theme_file, os.path.join(cinnamon_theme_dir, "cinnamon.css"))
        for item in items_to_replace:
            color = colors[item]
            try:
                if(color.startswith("#")):
                    r, g, b = hex_to_rgb(color)
                elif(color == "transparent"):
                    r, g, b = (0, 0, 0)
                else:
                    r, g, b = color
            except:
                continue

            cinnamon_css = cinnamon_css.replace(f"@{item}-rgb", f"{r}, {g}, {b}")
            cinnamon_css = cinnamon_css.replace(f"@{item}", color)

        if(all_prefs["sharp_corners"]):
            cinnamon_css += f"\n\n* {{border-radius: 0px !important;}}"

        with open(c_file, "w") as f:
            f.write(cinnamon_css)

        reset_cinnamon()

def clear_gtk_theme(folder):
    file_path = os.path.join(GLib.getenv("HOME"), ".config", folder, "gtk.css")
    with open(file_path, "w") as f:
        f.write(f"@import url(\"gtk-persistant.css\");\n")

def clear_shell_theme(folder):
    folder_path = os.path.join(GLib.getenv("HOME"), ".local", "share", "themes", "rewaita", folder)
    if(os.path.exists(folder_path)):
        shutil.rmtree(folder_path)

def set_to_default(reset_gnome, reset_cinnamon):
    clear_gtk_theme("gtk-3.0")
    clear_gtk_theme("gtk-4.0")
    clear_shell_theme("gnome-shell")
    clear_shell_theme("cinnamon")

    add_css_provider("", None)
    firefox_theme_plugin.reset()

    if("GNOME" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
        reset_gnome()

    if("Cinnamon" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
        reset_cinnamon()

def open_toast(window, message):
    window.toast_overlay.dismiss_all()
    window.toast_overlay.add_toast(Adw.Toast(timeout=3, title=message))
    
def edit_items(action, _, button, window, stack):
    if(button.has_css_class("success")):
        button.remove_css_class("success")
        for flowbox in [window.light_flowbox, window.dark_flowbox]:
            for theme in flowbox:
                child = theme.get_first_child().get_first_child()
                if(not child.has_css_class("success")):
                    child.set_sensitive(True)
                    window.light_button.set_sensitive(True); window.dark_button.set_sensitive(True);
                    continue
                child.remove_css_class("success"); child.remove_css_class("edit-button")
                child.disconnect_by_func(window.custom_page.edit_theme)
                child.connect("clicked", window.on_theme_button_clicked, child.theme, child.theme_type)
    else:
        button.add_css_class("success")
        for flowbox in [window.light_flowbox, window.dark_flowbox]:
            for theme in flowbox:
                child = theme.get_first_child().get_first_child()
                if(child.has_css_class("active-scheme")):
                    child.set_sensitive(False)
                    window.light_button.set_sensitive(False); window.dark_button.set_sensitive(False);
                    continue
                child.add_css_class("success")
                child.add_css_class("edit-button")
                child.disconnect_by_func(child.func)
                child.connect("clicked", window.custom_page.edit_theme, child.path, child.theme, child.theme_type, stack, button)

def make_deletable_card(button, flowbox, path):
    card = Gtk.Overlay(child=button)
    card.theme = button.theme

    def on_trash_clicked(trash):
        if(os.path.exists(path)):
            os.remove(path)
        flowbox.remove(card)

    trash = Gtk.Button(icon_name="user-trash-symbolic", margin_end=8, margin_bottom=8, halign=Gtk.Align.END, valign=Gtk.Align.END)
    trash.set_css_classes(["circular", "destructive-action"])
    trash.connect("clicked", on_trash_clicked)
    button.delete_button = trash
    card.add_overlay(trash)
    return card

def add_new_theme_button(theme_file, flowbox, on_theme_button_clicked, theme_type, active_theme=False):
    from .theme_page import load_colors_from_css, create_color_thumbnail_button
    
    colors = load_colors_from_css(theme_file)
    new_name = os.path.basename(theme_file)
    new_button = create_color_thumbnail_button(colors, os.path.splitext(new_name)[0], flowbox.snippet)
    new_button.connect("clicked", on_theme_button_clicked, new_name, theme_type)

    # Attributes
    new_button.func = on_theme_button_clicked
    new_button.path = os.path.join(GLib.get_user_data_dir(), "themes", theme_type, new_name)
    new_button.theme_type = theme_type
    new_button.theme = new_name

    already_exists = False
    for existing in flowbox:
        if(existing.get_first_child().theme == new_button.theme):
            already_exists = True

    if(not already_exists):
        flowbox.insert(make_deletable_card(new_button, flowbox, theme_file), -1)
        flowbox.invalidate_sort()

    if(active_theme):
        new_button.add_css_class("active-scheme")
        new_button.delete_button.set_sensitive(False)

def run_loading_task(parent, task_function, on_success=None):
    spinner = LoadingDialog()
    spinner.present(parent)

    def task_func(task, source_object, task_data, cancellable):
        success_val = task_function()
        if(on_success):
            on_success(success_val)
        task.return_value(success_val)
        
    def on_done(task, _):
        spinner.close()

    task = Gio.Task.new(None, None, on_done)
    task.run_in_thread(task_func)
    
def change_autostart(state):
    if(state == False):
        path = os.path.join(GLib.getenv("HOME"), ".config", "autostart", "rewaita.desktop")
        if(os.path.exists(path)):
            os.remove(path)
    else:
        with open(os.path.join(GLib.getenv("HOME"), ".config", "autostart", "rewaita.desktop"), "w") as file:
            if(Xdp.Portal().running_under_flatpak()):
                command = "flatpak run io.github.swordpuffin.rewaita --background"
            else:
                command = "rewaita --background"
            file.write(f"""
[Desktop Entry]
Type=Application
Name=io.github.swordpuffin.rewaita
X-XDP-Autostart=io.github.swordpuffin.rewaita
Exec={command}
DBusActivatable=true
X-Flatpak=io.github.swordpuffin.rewaita
                """)
