# wallpaper_dialog.py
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

import os
from gi.repository import Adw, Gtk, Gio, Gdk, GLib

from .image_modifier import make_new_image
from .image_to_css import make_new_theme

class WallpaperDialog(Adw.Dialog):
    folder_path = os.path.join(GLib.get_user_data_dir(), "wallpapers")

    def __init__(self, parent, run_function):
        super().__init__(content_width=360)
        self.parent_window = parent
        self.run_function = run_function
        is_theme = run_function == "make_new_theme"

        toolbar = Adw.ToolbarView()
        toolbar.add_top_bar(Adw.HeaderBar())
        self.set_child(toolbar)

        content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=18, margin_top=12, margin_bottom=24, margin_start=24, margin_end=24)
        toolbar.set_content(content)

        if(is_theme):
            self.folder_path = os.path.join(GLib.get_user_data_dir(), "themes")
            options = Adw.PreferencesGroup()

            self.name_row = Adw.EntryRow(title=_("Name (required)"))
            self.name_row.connect("changed", self.on_name_changed)
            options.add(self.name_row)

            self.toggle_group = Adw.ToggleGroup(valign=Gtk.Align.CENTER)
            self.toggle_group.add(Adw.Toggle(label=_("Light")))
            self.toggle_group.add(Adw.Toggle(label=_("Dark")))
            self.toggle_group.add_css_class("round")

            style_row = Adw.ActionRow(title=_("Type"))
            style_row.add_suffix(self.toggle_group)
            options.add(style_row)

            content.append(options)

        open_button = Gtk.Button(label=_("Open File…"), halign=Gtk.Align.CENTER)
        open_button.add_css_class("suggested-action")
        open_button.add_css_class("pill")
        open_button.connect("clicked", self.on_open_clicked)

        status = Adw.StatusPage(icon_name="folder-pictures-symbolic", title=_("Drop Image Here"), child=open_button)
        status.add_css_class("compact")

        self.drop_area = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.drop_area.add_css_class("card")
        self.drop_area.add_css_class("drop-area")
        self.drop_area.append(status)

        drop_target = Gtk.DropTarget.new(Gio.File, Gdk.DragAction.COPY)
        drop_target.connect("drop", self.on_drop)
        self.drop_area.add_controller(drop_target)
        content.append(self.drop_area)

        if(is_theme):
            self.drop_area.set_sensitive(False)
            self.set_focus(self.name_row)

        os.makedirs(self.folder_path, exist_ok=True)
        folder_group = Adw.PreferencesGroup()
        folder_row = Adw.ActionRow(title=_("Save Folder"), activatable=True)
        folder_row.add_prefix(Gtk.Image.new_from_icon_name("folder-symbolic"))
        folder_row.add_suffix(Gtk.Image.new_from_icon_name("adw-external-link-symbolic"))
        folder_row.connect("activated", self.on_open_folder)
        folder_group.add(folder_row)
        content.append(folder_group)

    def on_name_changed(self, row):
        has_text = row.get_text() != ""
        self.drop_area.set_sensitive(has_text)
        if(has_text):
            row.remove_css_class("error")
        else:
            row.add_css_class("error")

    def on_open_folder(self, row):
        folder = Gio.File.new_for_path(self.folder_path)
        Gio.AppInfo.launch_default_for_uri(folder.get_uri(), None)

    def on_open_clicked(self, button):
        image_filter = Gtk.FileFilter()
        image_filter.set_name(_("Image files"))
        for mime in ("image/svg+xml", "image/png", "image/jpeg", "image/webp"):
            image_filter.add_mime_type(mime)

        file_dialog = Gtk.FileDialog(default_filter=image_filter)
        file_dialog.open(self.parent_window, None, self.on_image_opened)

    def on_image_opened(self, file_dialog, result):
        try:
            file = file_dialog.open_finish(result)
        except GLib.Error:
            return
        self.run(file.get_path())

    def on_drop(self, target, value, x, y):
        self.run(value.get_path() or value.get_uri())
        return True

    def run(self, file_path):
        if(self.run_function == "make_new_image"):
            make_new_image(self.parent_window, file_path)
        else:
            make_new_theme(
                self.parent_window,
                file_path,
                self.name_row.get_text(),
                self.toggle_group.get_active() == 0,
            )
        self.close()
