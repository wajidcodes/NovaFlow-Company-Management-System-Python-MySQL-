"""
Light Theme - standalone light color palette and ttk styling

Step 2 of the light theme option (see issue #23). This module is
standalone: nothing imports it yet, so the current dark theme
behaviour is unchanged. Wiring into the app comes in a later step.

LIGHT_COLORS uses the same keys as COLORS in Style/config.py, so
code written against COLORS can use this palette without changes.
The light values reuse the light slate/indigo tones already present
in Style/config.py (bg_light, bg_input, primary_light, border_light).
"""
from tkinter import ttk

LIGHT_COLORS = {
    # Primary Brand Colors (Deep Blue/Indigo)
    'primary': '#4f46e5',        # Indigo 600
    'primary_hover': '#4338ca',  # Indigo 700
    'primary_light': '#e0e7ff',  # Indigo 100
    'primary_dark': '#312e81',   # Indigo 900

    # Backgrounds
    'bg_dark': '#e2e8f0',        # Slate 200 (light sidebar/header tone)
    'bg_card': 'white',
    'bg_light': '#f8fafc',       # Slate 50
    'bg_input': 'white',
    'bg_white': 'white',

    # Text
    'text_dark': '#1e293b',      # Slate 800
    'text_muted': '#64748b',     # Slate 500
    'text_light': '#94a3b8',     # Slate 400
    'text_white': 'white',

    # Semantic Colors
    'success': '#10b981',        # Emerald 500
    'success_bg': '#d1fae5',     # Emerald 100
    'warning': '#f59e0b',        # Amber 500
    'warning_bg': '#fef3c7',     # Amber 100
    'danger': '#ef4444',         # Red 500
    'danger_bg': '#fee2e2',      # Red 100
    'info': '#3b82f6',           # Blue 500
    'info_bg': '#dbeafe',        # Blue 100

    # Accents usually map to semantic or brand
    'accent_blue': '#60a5fa',
    'accent_purple': '#8b5cf6',

    # Borders
    'border': '#cbd5e1',         # Slate 300
    'border_light': '#e2e8f0',   # Slate 200
}

LIGHT_FONTS = {
    'primary': 'Segoe UI',
    'emoji': 'Segoe UI Emoji',
    'mono': 'Courier',
}


def apply_light_theme(root):
    """Apply the light ttk styling to a Tk root window.

    Mirrors ThemeManager.apply_theme in Style/theme_manager.py
    (clam base, Treeview, heading, scrollbar, combobox), using
    LIGHT_COLORS instead of the dark palette.
    """
    style = ttk.Style(root)
    style.theme_use('clam')

    style.configure("Treeview",
                    background="white",
                    foreground=LIGHT_COLORS['text_dark'],
                    fieldbackground="white",
                    rowheight=35,
                    font=(LIGHT_FONTS['primary'], 10),
                    borderwidth=0)

    style.configure("Treeview.Heading",
                    background=LIGHT_COLORS['bg_light'],
                    foreground=LIGHT_COLORS['text_muted'],
                    font=(LIGHT_FONTS['primary'], 10, 'bold'),
                    relief="flat")

    style.map("Treeview",
              background=[('selected', LIGHT_COLORS['primary_light'])],
              foreground=[('selected', LIGHT_COLORS['primary_dark'])])

    style.configure("Vertical.TScrollbar",
                    background=LIGHT_COLORS['bg_light'],
                    troughcolor="white",
                    borderwidth=0,
                    arrowsize=12)

    style.configure("TCombobox",
                    fieldbackground="white",
                    background="white",
                    arrowcolor=LIGHT_COLORS['text_muted'],
                    borderwidth=1)

    root.configure(bg=LIGHT_COLORS['bg_light'])


def get_light_card_style():
    """Return generic options for a card-like frame in the light theme."""
    return {
        'bg': 'white',
        'bd': 0,
        'highlightthickness': 1,
        'highlightbackground': LIGHT_COLORS['border_light'],
    }
