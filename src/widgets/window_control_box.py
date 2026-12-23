# window_control_box.py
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

import gi
from gi.repository import Gtk, Adw

def N_(s):
    return s

extras_info = {
    N_("Default"): "default",
    N_("Colored"): "colored",
    N_("MacOS"): "macos",
    N_("Breeze"): "breeze",
    N_("Hidden"): "hidden",
    N_("Mint"): "mint",
}


class ButtonBox(Gtk.Button):
    def __init__(self, control, current_config, window, flowbox):
        super().__init__(hexpand=True, css_classes=["card"])
        self.set_tooltip_text(_(control))

        previews = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
            halign=Gtk.Align.CENTER,
            can_target=False,
        )
        for pack_side in (Gtk.PackType.END, Gtk.PackType.START):
            window_controls = Gtk.WindowControls(side=pack_side, halign=Gtk.Align.CENTER)
            window_controls.set_css_classes([extras_info[control], "rewaita-display"])
            previews.append(window_controls)

        title = Gtk.Label(label=_(control), css_classes=["heading"])

        content = Gtk.Box(
            orientation=Gtk.Orientation.VERTICAL,
            spacing=12,
            margin_top=18,
            margin_bottom=14,
            margin_start=12,
            margin_end=12,
        )
        content.append(previews)
        content.append(title)

        self.set_child(content)
        self.connect(
            "clicked",
            window.on_window_control_clicked,
            extras_info[control],
            window,
            flowbox,
        )
        if(extras_info[control] == current_config):
            self.add_css_class("active-scheme")

class WindowControlBox(Gtk.Box):
    def __init__(self, window, current_config):
        super().__init__(
            orientation=Gtk.Orientation.VERTICAL,
            hexpand=True,
            margin_top=12,
            margin_bottom=12,
            margin_start=12,
            margin_end=12,
        )

        flowbox = Gtk.FlowBox(
            column_spacing=12,
            row_spacing=12,
            min_children_per_line=1,  # collapses nicely on narrow windows
            max_children_per_line=3,
            homogeneous=True,
            selection_mode=Gtk.SelectionMode.NONE,
        )
        for control in extras_info:
            flowbox.insert(ButtonBox(control, current_config, window, flowbox), -1)

        title = Gtk.Label(label=_("Window Controls"), margin_top=18, margin_bottom=18)
        title.add_css_class("title-2")
        group = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        group.append(title)
        group.append(flowbox)

        self.append(Adw.Clamp(maximum_size=1200, child=Gtk.Separator(margin_start=20, margin_end=20, margin_top=25)))
        self.append(Adw.Clamp(maximum_size=1200, child=group))
