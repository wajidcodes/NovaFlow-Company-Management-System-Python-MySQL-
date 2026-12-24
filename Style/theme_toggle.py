"""
Theme Toggle - button to switch between the existing theme and light theme.

Standalone module: nothing in the app imports this yet. Wiring it into a
view is a separate final step, so the app keeps working exactly as before
until then.

Note: switching recolours the ttk styles (Treeview, scrollbar, combobox)
and the root background. Widgets created with hard-coded colours keep
those colours until they are recreated.
"""
import tkinter as tk

from Style.config import COLORS, FONTS
from Style.light_theme import LIGHT_COLORS, apply_light_theme
from Style.theme_manager import ThemeManager


class ThemeToggle:
    """A button that switches the app between the existing and light theme.

    Usage (once wired in):
        toggle = ThemeToggle(parent_frame, root)
        toggle.pack(side="right", padx=10, pady=10)
    """

    def __init__(self, parent, root=None, initial="dark"):
        self.root = root if root is not None else parent.winfo_toplevel()
        self.current = initial if initial in ("dark", "light") else "dark"
        self.button = tk.Button(
            parent,
            text=self._label(),
            command=self.toggle,
            font=(FONTS['primary'], FONTS['size_base'], FONTS['weight_bold']),
            bd=0,
            cursor="hand2",
            padx=12,
            pady=6,
        )
        self._paint_button()

    def _label(self):
        return "Light theme" if self.current == "dark" else "Dark theme"

    def _paint_button(self):
        if self.current == "light":
            self.button.configure(
                bg=LIGHT_COLORS['primary'],
                fg=LIGHT_COLORS['text_white'],
                activebackground=LIGHT_COLORS['primary_hover'],
                activeforeground=LIGHT_COLORS['text_white'],
            )
        else:
            self.button.configure(
                bg=COLORS['primary'],
                fg=COLORS['text_white'],
                activebackground=COLORS['primary_hover'],
                activeforeground=COLORS['text_white'],
            )

    def toggle(self):
        """Switch to the other theme and return its name."""
        if self.current == "dark":
            apply_light_theme(self.root)
            self.current = "light"
        else:
            ThemeManager.apply_theme(self.root)
            self.current = "dark"
        self.button.configure(text=self._label())
        self._paint_button()
        return self.current

    def pack(self, **kwargs):
        self.button.pack(**kwargs)

    def grid(self, **kwargs):
        self.button.grid(**kwargs)
