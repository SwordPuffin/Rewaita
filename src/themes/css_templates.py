# css_templates.py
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

# Used in utils.py

no_pill_css = """
#panel .panel-button, .search-entry, .clock {
  border-radius: 12px;
}

.quick-toggle, .quick-toggle-has-menu {
  border-radius: 12px;
}

.quick-toggle-has-menu .quick-toggle {
  min-width: auto;
  max-width: auto;
}

.quick-toggle-has-menu .quick-toggle:ltr {
  border-radius: 12px 0 0 12px;
}

.quick-toggle-has-menu .quick-toggle:rtl {
  border-radius: 0 12px 12px 0;
}

.quick-toggle-has-menu .quick-toggle:ltr:last-child {
  border-radius: 12px;
}

.quick-toggle-has-menu .quick-toggle:rtl:last-child {
  border-radius: 12px;
}

.quick-toggle-has-menu .quick-toggle-menu-button:ltr {
  border-radius: 0 12px 12px 0;
}

.quick-toggle-has-menu .quick-toggle-menu-button:rtl {
  border-radius: 12px 0 0 12px;
}
"""

accent_tab_css_gs = """
#panel .panel-button:hover, .clock:hover,
#panel .panel-button:active, .clock:active{
  color: @accent-color !important;
}
"""

############################################

# Used in custom_theme_page.py

gnome_colors = {
    "Main Colors": {
        "description": "Used as the main window colors",
        "--window-bg-color": "#222226",
        "--window-fg-color": "#ffffff",
    },
    "Success Colors": {
        "description": "Used to indicate successful actions or high levels",
        "--success-color": "#78e9ab",
        "--success-bg-color": "#26a269",
        "--success-fg-color": "#ffffff",
    },
    "Destructive Colors": {
        "description": "Used on buttons to indicate destruction or dangerous actions like deleting files",
        "--destructive-color": "#ff938c",
        "--destructive-bg-color": "#c01c28",
        "--destructive-fg-color": "#ffffff",
    },
    "Warning Colors": {
        "description": "Used on a variety of widgets to indicate warnings or caution",
        "--warning-color": "#ffc252",
        "--warning-bg-color": "#cd9309",
        "--warning-fg-color": "#000000",
    },
    "Interface Colors": {
        "description": "Used on most background UI elements like text-views, buttons, and headerbars",
        "--view-bg-color": "#1d1d20",
        "--view-fg-color": "#ffffff",
        "--headerbar-bg-color": "#2e2e32",
        "--headerbar-fg-color": "#ffffff",
        "--card-bg-color": "#34343a",
        "--card-fg-color": "#ffffff",
    },
    "Named Colors": {
        "description": "Array of palette colors, used to separate UI elements and to give your theme some character",
        "--blue-1": "#99c1f1",
        "--blue-2": "#62a0ea",
        "--green-1": "#8ff0a4",
        "--yellow-1": "#f9f06b",
        "--orange-1": "#ffbe6f",
        "--red-1": "#f66151",
        "--purple-1": "#dc8add",
        "--purple-2": "#c061cb",
        "--brown-1": "#cdab8f",
        "--light-1": "#ffffff",
        "--light-5": "#9a9996",
        "--card-bg-color": "#77767b",
    }
}

titles = {
    "--window-bg-color": "Window Background Color",
    "--window-fg-color": "Window Text Color",
    "--success-color": "Standalone Color",
    "--success-bg-color": "Background Color",
    "--success-fg-color": "Text Color",
    "--destructive-color": "Standalone Color",
    "--destructive-bg-color": "Background Color",
    "--destructive-fg-color": "Text Color",
    "--warning-color": "Standalone",
    "--warning-bg-color": "Background Color",
    "--warning-fg-color": "Text Color",
    "--view-bg-color": "Text View Background Color",
    "--view-fg-color": "Text Color",
    "--headerbar-bg-color": "Headerbar Background Color",
    "--headerbar-fg-color": "Text Color",
    "--card-bg-color": "Button/Frame Background Color",
    "--card-fg-color": "Text Color",
    "--blue-1": "Blue",
    "--blue-2": "Teal",
    "--green-1": "Green",
    "--yellow-1": "Yellow",
    "--orange-1": "Orange",
    "--red-1": "Red",
    "--purple-1": "Pink",
    "--purple-2": "Purple",
    "--brown-1": "Brown",
    "--light-1": "Light",
    "--light-5": "Slate",
    "--card-bg-color": "Dark",
}

############################################

# Used in extra_options_box.py
transparency_css = """
.background {
	opacity: 0.92;
}
"""

border_css = """
window {
  border: none;
}

window.csd.maximized, window.csd.fullscreen, window.csd.tiled,
window.csd.tiled-top, window.csd.tiled-right, window.csd.tiled-bottom,
window.csd.tiled-left {
  border-radius: 0;
  border: none;
  transition: none;
}

window.csd:backdrop {
  transition: box-shadow 75ms cubic-bezier(0, 0, 0.2, 1);
  box-shadow: 0 8px 6px -5px rgba(0,0,0,0.2), 0 16px 15px 2px rgba(0,0,0,0.14),
              0 6px 18px 5px rgba(0,0,0,0.12), 0 0 0 2px var(--accent-bg-color),
              0 0 36px transparent;
}

window.csd, window.solid-csd, popover contents, dialog .background {
  transition: none;
  box-shadow: 0 8px 6px -5px rgba(0,0,0,0.2), 0 16px 15px 2px rgba(0,0,0,0.14),
              0 6px 18px 5px rgba(0,0,0,0.12), 0 0 0 2px var(--accent-bg-color),
              0 0 36px transparent;
}
"""

sharp_corners_css = """
* {
   border-radius: 0px;
}
"""

accent_tab_css_gtk4 = """
*:selected {
    color: var(--accent-bg-color);
}

*:checked:not(expander) {
    color: var(--accent-fg-color);
    background-color: var(--accent-bg-color);
}
"""

window_blur = """
window { opacity: 0.76; backdrop-filter: blur(12px); }

.shortcuts,
popover > contents,
popover > arrow,
sheet {
  background-color: color-mix(in srgb, var(--window-bg-color) 55%, transparent);
  backdrop-filter: blur(12px);
}

sheet > * {
	opacity: 0.72;
}
"""

dialog_blur = """
.shortcuts,
popover contents,
popover arrow,
sheet {
  background-color: color-mix(in srgb, var(--window-bg-color) 50%, transparent); backdrop-filter: blur(12px);
}

sheet > * {
	opacity: 0.72;
}

popover treeview {
  background-color: transparent;
}
"""
###############################################

# Used in firefox_gnome_theme.py

DEFAULT_TEMPLATE = """
:root, window {{
  --window-bg-color:   {window-bg-color};
  --window-fg-color:   {window-fg-color};
  --view-bg-color:     {view-bg-color};
  --view-fg-color:     {view-fg-color};
  --headerbar-bg-color:{headerbar-bg-color};
  --headerbar-fg-color:{headerbar-fg-color};
  --popover-bg-color:  {popover-bg-color};
  --popover-fg-color:  {popover-fg-color};
  --card-bg-color:     {card-bg-color};
  --card-fg-color:     {card-fg-color};
  --sidebar-bg-color:  {sidebar-bg-color};
  --sidebar-fg-color:  {sidebar-fg-color};
  --green-1:           {green-1};
  --yellow-1:          {yellow-1};
  --red-1:             {red-1};
  --accent-color:      {accent-color};
  --accent-fg-color:   {accent-fg-color};
  --window-border-color: {border-color};
}}

:root {{
  --toolbar-bgcolor: var(--headerbar-bg-color);
  --toolbar-color: var(--window-fg-color);
  --toolbar-field-background-color: var(--card-bg-color);
  --toolbar-field-color: var(--window-fg-color);
  --toolbar-field-focus-background-color: var(--card-bg-color);
  --toolbar-field-focus-color: var(--window-fg-color);
  --toolbar-field-border-color: transparent;
  --toolbar-field-focus-border-color: var(--accent-color);
  --toolbar-field-text-color-focus: var(--window-fg-color);
  --toolbox-non-lwt-bgcolor: var(--headerbar-bg-color);
  --toolbox-non-lwt-textcolor: var(--window-fg-color);
  --tab-selected-bgcolor: var(--card-bg-color);
  --tab-selected-textcolor: var(--window-fg-color);
  --tab-loading-fill: var(--accent-color);
  --tab-attention-icon-color: var(--accent-color);
  --tabpanel-background-color: var(--view-bg-color);
  --toolbarbutton-icon-fill: var(--card-fg-color);
  --toolbarbutton-icon-fill-attention: var(--accent-color);
  --toolbarbutton-hover-background: var(--card-bg-color);
  --toolbarbutton-active-background: var(--card-bg-color);
  --arrowpanel-background: var(--window-bg-color);
  --arrowpanel-color: var(--window-fg-color);
  --arrowpanel-border-color: var(--window-border-color);
  --arrowpanel-dimmed: var(--card-bg-color);
  --urlbarView-highlight-background: var(--headerbar-bg-color);
  --urlbarView-hover-background: var(--headerbar-bg-color);
  --urlbarView-highlight-color: var(--window-fg-color);
  --urlbar-box-bgcolor: var(--card-bg-color);
  --urlbar-box-hover-bgcolor: var(--card-bg-color);
  --sidebar-background-color: var(--sidebar-bg-color);
  --sidebar-text-color: var(--sidebar-fg-color);
  --focus-outline-color: var(--accent-color);
  --button-bgcolor: var(--card-bg-color);
  --button-hover-bgcolor: var(--headerbar-bg-color);
  --button-primary-bgcolor: var(--accent-color);
  --button-primary-color: var(--accent-fg-color);
  --zen-main-browser-background: var(--window-bg-color) !important;
  --zen-main-browser-background-toolbar: var(--window-bg-color) !important;
}}

:where(*:not(.footer-button, .footer-button *, .text-link,
      .titlebar-button *, separator, input[type="checkbox"],
      menuseparator, toolbarseparator, .zen-settings-button-primary, .urlbarView-url, [disabled])) {{
    color: var(--window-fg-color) !important;
}}


:where([disabled]) {{
    color: color-mix(in srgb, var(--window-fg-color) 50%, transparent) !important;
}}

separator, toolbarseparator, menuseparator {{
    color: var(--card-bg-color) !important;
}}

::selection {{
  background-color: var(--accent-color) !important;
  color: var(--accent-fg-color) !important;
}}

#input {{
    background-color: var(--card-bg-color) !important;
    border: none !important;
    color: var(--window-fg-color) !important;
}}

panel-list {{
    background-color: var(--window-bg-color) !important;
    border: var(--window-border-color) !important;
    color: var(--window-fg-color) !important;
}}

moz-message-bar {{
    background-color: var(--card-bg-color) !important;
}}

#main-window,
#browser {{
  background-color: var(--headerbar-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

#zen-appcontent-wrapper {{
    background-color: var(--headerbar-bg-color) !important;
}}

#titlebar,
.titlebar-spacer {{
  background-color: transparent !important;
}}

.titlebar-button {{
  background-color: transparent !important;
  color: var(--window-fg-color) !important;
  fill: var(--window-fg-color) !important;
}}

#star-button {{
	&[starred] {{
		fill: var(--accent-color) !important;
	}}
}}

#nav-bar,
#navigator-toolbox,
#toolbar-menubar,
.browser-toolbar {{
  background-color: var(--headerbar-bg-color) !important;
  color: var(--headerbar-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

:root:not(:has(#zen-tabbox-wrapper)) {{
  #TabsToolbar,
  .tabbrowser-arrowscrollbox,
  #tabbrowser-arrowscrollbox {{
    background-color: var(--window-bg-color) !important;
  }}
}}

:root:has(#zen-tabbox-wrapper) {{
  #TabsToolbar,
  .tabbrowser-arrowscrollbox,
  #tabbrowser-arrowscrollbox {{
    background-color: var(--headerbar-bg-color) !important;
  }}
}}

#zenThemeMarketplaceExport,
#zenThemeMarketplaceImport,
#zenThemeMarketplaceCheckForUpdates {{
    background-color: var(--card-bg-color) !important;
}}

@-moz-document regexp("chrome://.*settings.*") {{
  :root {{
    --zen-settings-background: var(--window-bg-color) !important;
    --zen-settings-sidebar-background: var(--headerbar-bg-color) !important;
    --zen-settings-sidebar-translucent-background: transparent !important;
    --zen-settings-card-background: var(--headerbar-bg-color) !important;
    --zen-settings-sticky-background: var(--card-bg-color) !important;

    --zen-settings-button-background: var(--headerbar-bg-color) !important;
    --zen-settings-button-background-hover: var(--headerbar-bg-color) !important;
    --zen-settings-hover-background: var(--card-bg-color) !important;

    --zen-settings-text-color: var(--window-fg-color) !important;
    --zen-settings-subtitle-color: var(--window-fg-color) !important;
    --zen-settings-muted-color: var(--window-fg-color) !important;
    --zen-settings-separator-color: var(--card-bg-color) !important;
    --zen-settings-sidebar-border-color: var(--card-bg-color) !important;

    --toggle-background-color: var(--accent-color) !important;
    --toggle-background-color-pressed: var(--accent-color) !important;
    --toggle-dot-background-color: var(--window-fg-color) !important;
    --toggle-dot-background-color-on-pressed: var(--accent-color) !important;
  }}

  .zen-settings-button-primary {{
    background: var(--accent-color) !important;
    color: var(--accent-fg-color) !important;
  }}

  menulist {{
    background-color: var(--card-bg-color) !important;
    color: var(--window-fg-color) !important;
  }}
}}

#zen-browser-background::before,
#zen-browser-background::after,
#navigator-toolbox .zen-toolbar-background,
#navigator-toolbox .zen-toolbar-background::before,
#navigator-toolbox .zen-toolbar-background::after {{
  background: var(--headerbar-bg-color) !important;
  border: none !important;
  outline: none !important;
}}

.tabbrowser-tab .tab-background {{
  background-color: var(--window-bg-color) !important;
}}

.tabbrowser-tab[selected] .tab-background,
.tabbrowser-tab[multiselected] .tab-background {{
  background-color: var(--card-bg-color) !important;
}}

.tabbrowser-tab:not([selected]):hover .tab-background {{
  background-color: var(--card-bg-color) !important;
}}

.tab-context-line {{
  background-color: var(--accent-color) !important;
}}

.tab-throbber[busy],
.tab-throbber[progress] {{
  --tab-loading-fill: var(--accent-color) !important;
}}

.tab-icon-stack,
.tab-icon-image,
.tab-secondary-label,
.tab-label-container {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

.tabbrowser-tab .tab-label {{
  color: var(--card-fg-color) !important;
}}

.tabbrowser-tab[selected] .tab-label,
.tabbrowser-tab:not([selected]):hover .tab-label {{
  color: var(--window-fg-color) !important;
}}

.tab-close-button {{
  color: var(--window-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

#tabs-newtab-button,
.tabs-newtab-button,
#alltabs-button {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

#sidebar-main > * #tabs-newtab-button:hover,
#sidebar-main > * .tabs-newtab-button:hover {{
  background-color: var(--card-bg-color) !important;
}}

#tabbrowser-tabs[orient="vertical"] .tabbrowser-tab:not([selected]):not([multiselected]) .tab-background {{
  background-color: transparent !important;
}}

/* keep the hover highlight */
#tabbrowser-tabs[orient="vertical"] .tabbrowser-tab:not([selected]):not([multiselected]):hover .tab-background {{
  background-color: var(--card-bg-color) !important;
}}

#tabbrowser-tabs[orient="vertical"] #tabs-newtab-button:hover,
#vertical-tabs-newtab-button:hover {{
    background-color: var(--card-bg-color) !important;
}}

/* tab groups */
tab-group {{
  --tab-group-color: var(--accent-color);
  --tab-group-color-invert: var(--accent-fg-color);
}}

.tab-group-label {{
  color: var(--accent-fg-color) !important;
}}

.tab-group-line {{
  background-color: var(--accent-color) !important;
}}

splitter,
#sidebar-splitter {{
  background-color: var(--card-bg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

/* ========================================================================
   5. FORM CONTROLS
   ======================================================================== */
input:not([type="checkbox"]):not(#urlbar-input):not(.urlbar-input),
textbox,
html|textarea,
html|select,
menulist {{
  background-color: var(--headerbar-bg-color) !important;
  border: none !important;
  outline: none !important;
}}

input:not([type="checkbox"]):not(#urlbar-input):not(.urlbar-input):focus,
textbox:focus-within,
html|textarea:focus {{
  border: 2px var(--accent-color) solid !important;
}}

input[type="checkbox"],
checkbox:not(.treenode-checkbox) > .checkbox-check {{
  appearance: none !important;
	border: 0 !important;
	border-radius: 6px !important;
	background-color: var(--headerbar-bg-color) !important;
	color: var(--window-fg-color) !important;
	height: 20px !important;
	width: 20px !important;
}}

input[type="checkbox"]:checked,
checkbox:not(.treenode-checkbox) > .checkbox-check[checked] {{
	background-color: var(--accent-color) !important;
	background-image: -moz-symbolic-icon(checkmark-symbolic) !important;
	background-size: 14px !important;
	background-repeat: no-repeat;
	background-position: center;
	color: var(--window-bg-color) !important;
	-moz-context-properties: fill;
}}

radio .radio-check {{
  background-color: var(--headerbar-bg-color) !important;
  border-color: var(--card-fg-color) !important;
}}

radio[selected] .radio-check,
radio .radio-check[selected] {{
  background-color: var(--accent-color) !important;
  border-color: var(--accent-color) !important;
}}

moz-toggle {{
  --toggle-background-color: var(--headerbar-bg-color);
  --toggle-background-color-pressed: var(--accent-color);
  --toggle-border-color: var(--card-fg-color);
  --toggle-dot-background-color: var(--window-fg-color);
}}

.button-background.labelled {{
    background-color: var(--headerbar-bg-color) !important;
}}

.button-background.labelled:hover {{
    filter: brightness(110%) !important;
}}

/* ========================================================================
   6. URLBAR, SEARCH, PAGE ACTIONS
   ======================================================================== */
#urlbar,
#urlbar-background,
.urlbar-input-container,
#searchbar,
.searchbar-textbox {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

#urlbar {{
    border-radius: 999px !important;
}}

#urlbar:focus-within,
#urlbar[focused="true"] {{
  background-color: var(--card-bg-color) !important;
  border-color: var(--accent-color) !important;
}}

#urlbar-input,
.urlbar-input {{
  color: var(--window-fg-color) !important;
  background-color: transparent !important;
}}

.urlbarView-row[label]::before {{
  color: var(--window-fg-color) !important;
}}

#identity-box,
#identity-icon,
#identity-permission-box,
#notification-popup-box,
#urlbar-label-box,
.urlbar-page-action,
#page-action-buttons {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

#urlbar-searchmode-switcher,
.urlbar-searchmode-button {{
  background-color: transparent !important;
  color: var(--card-fg-color) !important;
}}

#urlbar-searchmode-switcher:hover,
.urlbar-searchmode-button:hover {{
  background-color: var(--headerbar-bg-color) !important;
}}

#tracking-protection-icon-container {{
  color: var(--accent-color) !important;
  fill: var(--accent-color) !important;
}}

#unified-extensions-button {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

.urlbar-background,
.urlbarView-background,
.urlbarView-body-inner,
#PopupSearchAutoComplete {{
  background-color: var(--card-bg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

.urlbarView-row,
.urlbarView-title,
.urlbarView-action {{
  color: var(--window-fg-color) !important;
}}

.urlbarView-row[selected],
.urlbarView-row:hover {{
  background-color: var(--headerbar-bg-color) !important;
}}

.urlbarView-button:hover {{
    background-color: var(--window-fg-color) !important;
    color: var(--window-bg-color) !important;
}}

.urlbarView-url,
.urlbarView-emphasize {{
  color: var(--accent-color) !important;
}}

.urlbarView-tags,
.urlbarView-title-separator {{
  color: var(--card-fg-color) !important;
}}

.search-one-offs,
.searchbar-engine-one-off-item {{
  background-color: transparent !important;
  color: var(--card-fg-color) !important;
}}

.searchbar-engine-one-off-item:hover,
.searchbar-engine-one-off-item[selected] {{
  background-color: var(--headerbar-bg-color) !important;
}}

toolbar toolbarbutton, .toolbarbutton-1 {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
  background-color: transparent !important;
}}

toolbar toolbarbutton:not([disabled]):hover > .toolbarbutton-icon,
toolbar toolbarbutton:not([disabled]):hover > .toolbarbutton-text,
toolbar toolbarbutton:not([disabled]):hover > .toolbarbutton-badge-stack,
.toolbarbutton-1:not([disabled]):hover > .toolbarbutton-icon,
.toolbarbutton-1:not([disabled]):hover > .toolbarbutton-badge-stack {{
  color: var(--window-fg-color) !important;
  fill: var(--window-fg-color) !important;
}}

toolbar toolbarbutton:not([disabled]):hover,
.toolbarbutton-1:not([disabled]):hover {{
  color: var(--window-fg-color) !important;
  fill: var(--window-fg-color) !important;
}}

toolbar toolbarbutton:hover {{
  background-color: transparent !important;
}}

.toolbarbutton-1:not([disabled]):hover > .toolbarbutton-icon {{
  background-color: var(--card-bg-color) !important;
}}

toolbar toolbarbutton:active,
.toolbarbutton-1:active,
toolbar toolbarbutton[open="true"] {{
  background-color: transparent !important;
  color: var(--window-fg-color) !important;
  fill: var(--window-fg-color) !important;
}}

#downloads-button[attention],
#downloads-button[attention="success"] {{
  color: var(--accent-color) !important;
  fill: var(--accent-color) !important;
}}

#PersonalToolbar,
#bookmarks-toolbar {{
  background-color: var(--headerbar-bg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

.bookmark-item,
#PersonalToolbar toolbarbutton {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

.bookmark-item:hover,
#PersonalToolbar toolbarbutton:hover {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

/* ========================================================================
   9. MENUS, PANELS, POPUPS
   ======================================================================== */
menupopup,
panel,
.panel-arrowcontent {{
  color: var(--window-fg-color) !important;
  --panel-border-color: var(--window-border-color) !important;
}}

panel,
#mainPopupSet,
.panel-viewcontainer,
panelmultiview {{
  --panel-background: var(--window-bg-color) !important;
  --panel-border-color: var(--window-border-color) !important;
  --arrowpanel-background: var(--window-bg-color) !important;
  --arrowpanel-border-color: var(--window-border-color) !important;
  --arrowpanel-color: var(--window-fg-color) !important;
}}

panel::part(content),
.panel-arrowcontent {{
  border-color: var(--window-border-color) !important;
}}

panel > * {{
    background-color: var(--window-bg-color) !important;
    color: var(--window-fg-color) !important;
}}

panel, panel[remote] {{
	--arrowpanel-background: var(--window-bg-color) !important;
	--arrowpanel-color: var(--window-fg-color) !important;
}}

.menupopup-arrowscrollbox:not(#tabgroup-panel-content) {{
  background: var(--window-bg-color) !important;
}}

#appMenu-mainView,
.PanelUI-subView,
.panel-header,
.panel-subview-body,
.panel-banner-item {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

.subviewbutton {{
  background-color: transparent !important;
  color: var(--window-fg-color) !important;
}}

.subviewbutton:not([disabled]):hover,
.subviewbutton:not([disabled])[_moz-menuactive],
.subviewbutton[checked="true"] {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

menuitem,
menu,
menucaption,
.menu-accel,
.menu-text,
.menu-iconic-icon {{
  color: var(--window-fg-color) !important;
}}

menuitem:hover,
menu:hover,
menuitem[_moz-menuactive="true"],
menu[_moz-menuactive="true"] {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

menuseparator {{
  border-color: var(--window-fg-color) !important;
}}

/* info popups from the urlbar */
#identity-popup,
#protections-popup,
#permission-popup,
#unified-extensions-view,
.identity-popup-section,
.protections-popup-category,
.protections-popup-footer,
.permission-popup-permission-item {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

.protections-popup-category:hover {{
  background-color: var(--card-bg-color) !important;
}}

.unified-extensions-item {{
    background-color: transparent !important;
}}

popupnotification,
.popup-notification-body,
.popup-notification-header {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

.popup-notification-primary-button {{
  background-color: var(--accent-color) !important;
  color: var(--accent-fg-color) !important;
}}

.popup-notification-secondary-button {{
  background-color: var(--headerbar-bg-color) !important;
  border-color: transparent !important;
  border-radius: 999px !important;
}}

.popup-notification-secondary-button:not([disabled]):hover {{
    filter: brightness(110%) !important;
}}

.popup-notification-dropmarker {{
  background-color: var(--headerbar-bg-color) !important;
}}

.popup-notification-primary-button.footer-button:not([disabled]):hover {{
    filter: brightness(110%) !important;
}}

#PopupAutoComplete {{
  --panel-background-color: var(--window-bg-color) !important;
  --panel-border-color: var(--window-border-color) !important;
}}

#tab-preview-panel {{
  --panel-background-color: var(--window-bg-color) !important;
  --panel-border-color: var(--window-border-color) !important;
  color: var(--window-fg-color) !important;
}}

tooltip,
.tooltip-label,
.tab-preview {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
  border-color: var(--window-border-color) !important;
}}

/* ========================================================================
   10. SIDEBAR
   ======================================================================== */
#sidebar-box,
#sidebar {{
  background-color: var(--sidebar-bg-color) !important;
  color: var(--sidebar-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

#sidebar-header {{
  background-color: var(--headerbar-bg-color) !important;
  color: var(--headerbar-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

/* #sidebar-main is a shadow-DOM component: only variables reach inside it */
#sidebar-main {{
  --sidebar-background-color: var(--sidebar-bg-color);
  --sidebar-text-color: var(--sidebar-fg-color);
  --button-background-color-hover: var(--card-bg-color);
  --button-background-color-active: var(--card-bg-color);
}}

/* ========================================================================
   11. FIND BAR, NOTIFICATIONS, SCROLLBARS, STATUS
   ======================================================================== */
findbar,
#FindToolbar,
.findbar-container {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

.findbar-textbox {{
  background-color: var(--view-bg-color) !important;
  color: var(--view-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

.findbar-textbox[status="notfound"] {{
  background-color: color-mix(in srgb, var(--red-1) 30%, var(--view-bg-color)) !important;
}}

.findbar-button,
.findbar-closebutton,
.findbar-find-status {{
  color: var(--card-fg-color) !important;
  fill: var(--card-fg-color) !important;
}}

.found-matches {{
  color: var(--accent-color) !important;
}}

notification,
.notification-message,
.notificationbox,
.notificationbox-stack,
.infobar {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

scrollbar {{
  background-color: var(--card-bg-color) !important;
}}

scrollbar thumb,
scrollbarbutton {{
  background-color: var(--card-bg-color) !important;
}}

scrollbar thumb:hover {{
  background-color: var(--card-fg-color) !important;
}}

* {{
  scrollbar-color: var(--card-fg-color) var(--card-bg-color);
}}

#statuspanel-label {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

#fullscreen-warning,
#fullscreen-exit-button {{
  background-color: var(--card-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

/* ========================================================================
   12. BOOKMARK EDIT PANEL
   ======================================================================== */
#editBMPanel_namePicker,
#editBMPanel_tagsField {{
  border: none !important;
  background-color: var(--card-bg-color) !important;
}}

#editBMPanel_folderMenuList,
#editBMPanel_foldersExpander,
#editBMPanel_tagsSelectorExpander {{
  background-color: var(--card-bg-color) !important;
  border: none !important;
}}

#editBMPanel_folderTree,
#editBMPanel_tagsSelector {{
  appearance: none !important;
  background-color: var(--card-bg-color) !important;
  border: none !important;
}}

/* ========================================================================
   13. DOWNLOADS PANEL, LIBRARY, TREES
   ======================================================================== */
#downloadsListBox,
#downloadsFooter,
richlistbox,
richlistitem {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

richlistitem[selected],
richlistitem:hover {{
  background-color: var(--card-bg-color) !important;
}}

.downloadMainArea,
.downloadDetails {{
  background-color: transparent !important;
}}

#downloadsPanel .downloadButton {{
  background-color: transparent !important;
  border: none !important;
}}

#downloadsPanel .downloadButton:hover {{
  background-color: color-mix(in srgb, var(--window-fg-color) 12%, transparent) !important;
}}

#placesToolbar,
#places-treecontainer,
tree,
treechildren,
treecol,
.tree-columnpicker {{
  background-color: var(--view-bg-color) !important;
  color: var(--view-fg-color) !important;
  border-color: var(--card-bg-color) !important;
}}

treechildren::-moz-tree-row(selected),
treechildren::-moz-tree-row(hover) {{
  background-color: var(--card-bg-color) !important;
}}

treechildren::-moz-tree-cell-text(selected) {{
  color: var(--window-fg-color) !important;
}}

/* ========================================================================
   14. CUSTOMIZE MODE, DIALOGS
   ======================================================================== */
#customization-content-container {{
    background-color: var(--window-bg-color) !important;
}}

#customization-panel-container .panel-arrowcontent, #customization-footer {{
    background-color: var(--card-bg-color) !important;
}}

#customization-container,
#customization-palette,
#customization-header {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}

.footer-button:not([disabled]) {{
  &[default], &.primary {{
    background-color: var(--accent-color) !important;
    color: var(--accent-fg-color) !important;
    border-radius: 999px !important;
    border-color: transparent !important;

    * {{
      background: transparent !important;
      color: inherit !important;
    }}
  }}
}}

.text-link {{
    color: var(--accent-color) !important;
}}

#commonDialog, #commonDialogWindow {{
    --background-color-canvas: var(--window-bg-color) !important;
}}

button {{
  --button-background-color-primary: var(--card-bg-color) !important;
  --button-background-color-primary-hover: var(--headerbar-bg-color) !important;
  --button-background-color-hover: var(--card-bg-color) !important;
  --button-background-color-primary-active: var(--card-bg-color) !important;
  --button-background-color-active: var(--headerbar-bg-color) !important;
  --button-text-color-primary-active: var(--window-fg-color) !important;
  --button-border-color-primary: var(--accent-color) !important;
  --button-border: var(--card-bg-color) !important;
  --button-border-color-hover: var(--headerbar-bg-color) !important;
  --button-text-color-primary: var(--window-fg-color) !important;
  --focus-outline-color: var(--accent-color) !important;
}}

menupopup {{
  --panel-border-color: var(--window-border-color) !important;
}}

menupopup::part(content),
.panel-arrowcontent {{
  border: 1px solid var(--window-border-color) !important;
}}

#commonDialog,
#commonDialogWindow,
dialog,
dialog-box,
.dialogBox,
.dialogFrame,
.tab-dialog-box,
.dialogOverlay,
.dialog-button-box {{
  border: 1px solid var(--window-border-color) !important;
}}

dialog,
dialog-box,
.dialogBox,
.tab-dialog-box,
.dialog-button-box {{
  background-color: var(--window-bg-color) !important;
  color: var(--window-fg-color) !important;
}}
"""

FFG_TEMPLATE = """
* {{
  color: {window-fg-color};
}}

:root {{
    --gnome-browser-before-load-background:        {window-bg-color};
    --gnome-accent-bg:                             {accent-color};
    --gnome-accent:                                {accent-color};
    --gnome-window-background:                     {window-bg-color};
    --gnome-window-color:                          {window-fg-color};
    --gnome-tabbar-tab-color:                      {window-fg-color};
    --gnome-tabbar-tab-active-color:               {window-fg-color};
    --gnome-toolbar-background:                    {window-bg-color};
    --gnome-toolbar-color:                         {window-fg-color};
    --gnome-toolbar-icon-fill:                     {window-fg-color};
    --gnome-inactive-window-background:            {window-bg-color};
    --gnome-inactive-toolbar-color:                {window-bg-color};
    --gnome-inactive-toolbar-border-color:         {headerbar-bg-color};
    --gnome-inactive-toolbar-icon-fill:            {window-fg-color};
    --gnome-menu-background:                       {window-bg-color};
    --gnome-headerbar-background:                  {window-bg-color};
    --gnome-button-destructive-action-background:  {red-1};
    --gnome-entry-color:                           {view-fg-color};
    --gnome-inactive-entry-color:                  {view-fg-color};
    --gnome-selected-color:                        {card-bg-color};
    --gnome-sidebar-background:                    {window-bg-color};
    --gnome-switch-slider-background:              {view-bg-color};
    --gnome-switch-active-slider-background:       {accent-color};
    --gnome-inactive-tabbar-tab-background:        {window-bg-color};
    --gnome-inactive-tabbar-tab-active-background: {card-bg-color};
    --gnome-tabbar-tab-background:                 {card-bg-color};
    --gnome-tabbar-tab-hover-background:           {headerbar-bg-color};
    --gnome-tabbar-tab-active-background:          {card-bg-color};
    --gnome-tabbar-tab-active-hover-background:    {card-bg-color};
    --gnome-tabbar-tab-active-background-contrast: transparent;
    --gnome-tabbar-tab-close-overlay-bg:           transparent;
}}

:root:-moz-window-inactive {{
    --gnome-window-color: {window-fg-color};
}}


.tab-background {{
  &:is([selected], [multiselected]) {{
    background-color: var(--gnome-tabbar-tab-active-background) !important;
  }}
}}

.tab-content {{
    #tabbrowser-tabs[orient="horizontal"] & {{
        &:not([pinned])::before {{
			background: transparent !important;
		}}
	}}
}}

.menupopup-arrowscrollbox {{
	background-color: var(--gnome-window-background) !important;
}}

#tab-preview-panel {{
  --panel-background-color: var(--gnome-window-background) !important;
}}
"""

COLORED_TEMPLATE = """
.titlebar-buttonbox {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}}


.titlebar-button {{
    border-radius: 100%;
    height: 24px !important;
    width: 42px !important;
    margin: 0 -2px !important;
}}

.titlebar-button.titlebar-close {{
    background-color: alpha(var(--red-1), 0.85) !important;
    color: var(--red-1) !important;

    &:not([disabled]):hover {{
      > image {{
            display: revert !important;
            color: var(--red-1) !important;
            fill: var(--red-1) !important;
        }}
    }}
}}

.titlebar-button.titlebar-min,
.titlebar-button.titlebar-min:hover {{
    background-color: alpha(var(--yellow-1), 0.85) !important;
    color: var(--yellow-1) !important;

    &:not([disabled]):hover {{
      > image {{
            display: revert !important;
            color: var(--yellow-1) !important;
            fill: var(--yellow-1) !important;
        }}
    }}
}}
.titlebar-button.titlebar-restore,
.titlebar-button.titlebar-restore:hover,
.titlebar-button.titlebar-max,
.titlebar-button.titlebar-max:hover {{
    background-color: alpha(var(--green-1), 0.85) !important;
    color: var(--green-1) !important;

   &:not([disabled]):hover {{
      > image {{
            display: revert !important;
            color: var(--green-1) !important;
            fill: var(--green-1) !important;
        }}
    }}
}}
"""

MACOS_TEMPLATE = """
.titlebar-buttonbox {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    margin: 2px;
}}

.titlebar-button {{
    border-radius: 100% !important;
    height: 17px !important;
    width: 17px !important;
    transition: filter 0.1s ease;
    position: center;
    margin: 0 4px !important;
    padding: 0 !important;

    &::-moz-window-inactive {{
        filter: opacity(0.4) saturate(0);
    }}
}}

.titlebar-button:not(:hover) > image {{
      display: none;
}}

.titlebar-button.titlebar-close {{
    background: var(--red-1) !important;
    &:not([disabled]):hover {{
        > image {{
            display: revert !important;
            color: var(--window-bg-color) !important;
            fill: var(--window-bg-color) !important;
        }}
    }}
    &:not([disabled]):active {{
        filter: none;
    }}
}}

.titlebar-button.titlebar-min {{
    background: var(--yellow-1) !important;
    &:not([disabled]):hover {{
        > image {{
            display: revert !important;
            color: var(--window-bg-color) !important;
            fill: var(--window-bg-color) !important;
        }}
    }}
    &:not([disabled]):active {{
        filter: none;
    }}
}}

.titlebar-button.titlebar-max,
.titlebar-button.titlebar-restore {{
    background: var(--green-1) !important;
    &:not([disabled]):hover {{
        > image {{
            display: revert !important;
            color: var(--window-bg-color) !important;
            fill: var(--window-bg-color) !important;
        }}
    }}
    &:not([disabled]):active {{
        filter: none;
    }}
}}
"""

HIDDEN_TEMPLATE = """
.titlebar-buttonbox {{
    display: none;
}}
"""

MINT_TEMPLATE = """
.titlebar-buttonbox {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}}

.titlebar-button {{
    border-radius: 100%;
    height: 24px !important;
    width: 24px !important;
    margin: 0 4px !important;
    align-items: center !important;
    justify-content: center !important;
    padding: 0 !important;
}}

.titlebar-button.titlebar-close:not(:hover) > image,
.titlebar-button.titlebar-min:not(:hover) > image,
.titlebar-button.titlebar-max:not(:hover) > image,
.titlebar-button.titlebar-restore:not(:hover) > image {{
    background-color: transparent !important;
}}

.titlebar-button.titlebar-close {{
    background-color: var(--accent-color) !important;
    color: var(--window-bg-color) !important;

    &:not([disabled]):hover {{
      > image {{
            display: revert !important;
            color: var(--window-bg-color) !important;
            fill: var(--window-bg-color) !important;
        }}
    }}
}}
"""

BREEZE_TEMPLATE = """
.titlebar-buttonbox {{
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    gap: 2px !important;
    margin: 0 8px !important;
}}

.titlebar-button {{
    border-radius: 100% !important;
    margin: 0 3px !important;
    padding: 0 !important;
    height: 20px !important;
    width: 20px !important;
    align-items: center !important;
    justify-content: center !important;
    transition: background-color 0.15s ease !important;
    color: var(--window-fg-color) !important;
}}

.titlebar-button.titlebar-close > image,
.titlebar-button.titlebar-min > image,
.titlebar-button.titlebar-max > image,
.titlebar-button.titlebar-restore > image {{
    margin: 0 !important;
}}


.titlebar-button:not(:hover) > image {{
    background-color: transparent !important;
}}

.titlebar-button.titlebar-min:hover,
.titlebar-button.titlebar-max:hover,
.titlebar-button.titlebar-restore:hover {{
    background-color: var(--window-fg-color) !important;
    & > .toolbarbutton-icon {{
        -moz-context-properties: fill, fill-opacity, stroke, stroke-opacity !important;
        fill: var(--window-bg-color) !important;
    }}
}}

.titlebar-button.titlebar-restore:hover {{
    & > .toolbarbutton-icon {{
        box-shadow: inset 0 0 0 2px var(--window-bg-color) !important;
    }}
}}

.titlebar-button.titlebar-max {{
  & > .toolbarbutton-icon {{
    list-style-image: url(chrome://global/skin/icons/arrow-up.svg) !important;
    -moz-context-properties: fill, fill-opacity, stroke, stroke-opacity !important;
    fill: var(--window-fg-color) !important;
    color: transparent !important;
    width: 18px !important;
    height: 18px !important;
  }}

    &:not([disabled]):hover > image {{
      color: transparent !important;
    }}
}}

.titlebar-button.titlebar-close {{
  & > .toolbarbutton-icon {{
    list-style-image: url(chrome://global/skin/icons/close.svg) !important;
    -moz-context-properties: fill, fill-opacity, stroke, stroke-width !important;
    fill: var(--window-fg-color) !important;
    color: transparent !important;
    width: 14px !important;
    height: 14px !important;
  }}

    &:not([disabled]):hover > image {{
      color: transparent !important;
    }}
}}

.titlebar-button.titlebar-close:hover {{
  background-color: var(--red-1) !important;
   &:not([disabled]):hover > image {{
      fill: var(--window-bg-color) !important;
  }}
}}

.titlebar-button.titlebar-restore {{
  & > .toolbarbutton-icon {{
    background-image: none !important;
    box-shadow: inset 0 0 0 2px var(--window-fg-color) !important;
    border-radius: 1px !important;
    width: 13px !important;
    height: 13px !important;
    transform: rotate(45deg) !important;
  }}
}}

.titlebar-button.titlebar-min {{
  & > .toolbarbutton-icon {{
    list-style-image: url(chrome://global/skin/icons/arrow-down.svg) !important;
    -moz-context-properties: fill, fill-opacity, stroke, stroke-opacity !important;
    fill: var(--window-fg-color) !important;
    color: transparent !important;
    width: 18px !important;
    height: 18px !important;
  }}
  &:not([disabled]):hover > image {{
      color: transparent !important;
  }}
}}
"""

###############################################

# Used in image_to_css.py

CSS_TEMPLATE = """:root {{
  --window-bg-color: {window_bg};
  --window-fg-color: {window_fg};
  --view-bg-color: {view_bg};
  --view-fg-color: {view_fg};
  --headerbar-bg-color: {headerbar_bg};
  --headerbar-backdrop-color: {headerbar_backdrop};
  --headerbar-fg-color: {headerbar_fg};
  --popover-bg-color: {popover_bg};
  --popover-fg-color: {popover_fg};
  --dialog-bg-color: var(--popover-bg-color);
  --dialog-fg-color: var(--popover-fg-color);
  --card-bg-color: {card_bg};
  --card-fg-color: {card_fg};
  --sidebar-bg-color: {sidebar_bg};
  --sidebar-fg-color: {sidebar_fg};
  --sidebar-backdrop-color: var(--sidebar-bg-color);
  --sidebar-border-color: {sidebar_border};
  --secondary-sidebar-bg-color: var(--sidebar-bg-color);
  --secondary-sidebar-fg-color: var(--sidebar-fg-color);
  --secondary-sidebar-backdrop-color: var(--sidebar-backdrop-color);
  --secondary-sidebar-border-color: var(--sidebar-border-color);
{accent_lines}
}}
toast {{
  background-color: var(--window-bg-color);
  color: var(--window-fg-color);
}}
.inline {{
  background-color: rgba(0, 0, 0, 0);
}}
"""
