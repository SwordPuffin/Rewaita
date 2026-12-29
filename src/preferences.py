# preferences.py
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

import gi, os, json
from gi.repository import GLib

class Preferences:
    DEFAULTS = {
        "light_theme": "default",
        "dark_theme": "default",
        "window_controls": "default",
        "modify_gtk3_theme": True,
        "modify_gnome_shell": True,
        "modify_cinnamon_shell": True,
        "run_in_background": True,
        "transparency": False,
        "window_borders": False,
        "sharp_corners": False,
        "color_override": 0,
        "firefox_theme": False,
        "accent_fg": 0,
        "accent_tabs": False,
        "blur": 0,
        "light_text": False,
        "modify_panel_background": 0,
        "panel_bg_color": None,
        "no_pills": False,
        "accent": "'blue'"
    }

    def __init__(self):
        self.pref_dir = GLib.get_user_data_dir()
        self.pref_file = os.path.join(self.pref_dir, "prefs.json")
        if(not os.path.exists(self.pref_file)):
            self.make_file()

    def write(self, data):
        os.makedirs(self.pref_dir, exist_ok=True)
        with open(self.pref_file, "w") as f:
            json.dump(data, f, indent=4)

    def make_file(self):
        self.write(self.DEFAULTS)

    def get(self, key):
        try:
            with open(self.pref_file, "r") as f:
                prefs = json.load(f)
                return prefs.get(key, self.DEFAULTS.get(key))
        except:
            self.make_file()
            return self.DEFAULTS.get(key)

    def set(self, key, value):
        try:
            with open(self.pref_file, "r") as f:
                prefs = json.load(f)
        except:
            prefs = self.DEFAULTS

        prefs[key] = value
        self.write(prefs)

    def save(self, win):
        data = dict()
        for pref in self.DEFAULTS.keys():
            data[pref] = getattr(win, pref)
        self.write(data)

    def get_all(self):
        try:
            with open(self.pref_file, "r") as f:
                return json.load(f)
        except:
            self.make_file()
            return dict(self.DEFAULTS)
