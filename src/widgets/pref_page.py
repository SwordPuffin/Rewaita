# pref_page.py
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

import gi, os, shutil
from gi.repository import Gtk, Adw, GLib, Xdp
from .extra_options_box import OptionsBox
from .accent_box import AccentBox
from .utils import change_autostart, clear_gtk_theme, clear_shell_theme

class PrefPage(Gtk.Box):
    def __init__(self, win):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, valign=Gtk.Align.CENTER, spacing=32, margin_start=12, margin_end=12, margin_bottom=12)

        if(not "GNOME" in (GLib.getenv("XDG_CURRENT_DESKTOP") or "")):
            self.append(Adw.Clamp(maximum_size=800, child=AccentBox(win)))
        self.append(OptionsBox(win))
        prefs_page = Adw.PreferencesGroup()
        prefs_page.set_title(_("Preferences"))

        toggle_group = Adw.PreferencesGroup()
        prefs_page.add(toggle_group)

        for row_values in [
            ("Generate GTK-3.0 Theme", "Highly recommended for all users", "modify_gtk3_theme"),
            ("Generate GNOME Shell Theme", "For GNOME users", "modify_gnome_shell"),
            ("Generate Cinnamon Theme", "For Cinnamon users", "modify_cinnamon_shell"),
            ("Generate Firefox CSS Theme", "May conflict with existing theme", "firefox_theme"),
            ("Run in background", "For users who swap between light/dark mode", "run_in_background")
        ]:
            state = getattr(win, row_values[2])
            row = Adw.SwitchRow(title=_(row_values[0]), subtitle=_(row_values[1]), active=state)
            row.connect("notify::active", self.on_pref_toggle_switched, row_values[2], win)
            toggle_group.add(row)

        self.append(prefs_page)

    def on_pref_toggle_switched(self, switch, _pspec, key, win):
        state = switch.get_active()
        setattr(win, key, state)
        win.save_prefs()
        if(key == "modify_gtk3_theme"):
            if(not state):
                clear_gtk_theme("gtk-3.0")
            else:
                win.on_theme_selected()
        elif(key == "modify_gnome_shell"):
            if(not state):
                clear_shell_theme("gnome-shell")
            win.on_theme_selected()
        elif(key == "run_in_background"):
            change_autostart(state)
        else:
            win.on_theme_selected()

