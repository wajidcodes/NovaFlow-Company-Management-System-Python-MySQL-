"""
SpaceX Company Management System
Main Application Entry Point

Refactored to use MVC-like architecture.
"""
import tkinter as tk
from tkinter import messagebox
from dotenv import load_dotenv

from config.database import get_db_connection
from utils.logger import setup_logger
from services.auth_service import AuthService
from views.dashboard_view import DashboardView
from dialogs.login import LoginWindow
from Style.theme_manager import ThemeManager
from Style.theme_toggle import ThemeToggle

# Setup logging
logger = setup_logger(__name__)

# Load environment variables
load_dotenv()

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("NovaFlow Enterprise Systems")
        self.root.state('zoomed')
        
        # Apply Theme
        ThemeManager.apply_theme(self.root)
        
        # Services
        self.auth_service = AuthService()
        
        # State
        self.current_user = None
        
        # Start with Login
        self.show_login()

    def show_login(self):
        """Display login screen"""
        self.clear_root()
        self.login_view = LoginWindow(self.root, self.on_login_success)
        self._add_theme_toggle()

    def on_login_success(self, user_data):
        """Handle successful login"""
        self.current_user = user_data
        logger.info(f"User logged in: {user_data['email']}")
        self.show_dashboard()

    def show_dashboard(self):
        """Display main dashboard"""
        self.clear_root()
        # Initialize Dashboard View
        DashboardView(self.root, self.current_user, self.logout)
        self._add_theme_toggle()

    def logout(self):
        """Handle logout"""
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            logger.info(f"User logged out: {self.current_user['email']}")
            self.current_user = None
            self.show_login()

    def clear_root(self):
        """Clear all widgets from root"""
        for widget in self.root.winfo_children():
            widget.destroy()

    def _add_theme_toggle(self):
        """Add the light/dark theme toggle at the top-right.

        Called at the end of show_login() and show_dashboard() because
        clear_root() destroys all root children. ThemeToggle has no
        place() helper, so its button is placed directly.
        """
        toggle = ThemeToggle(self.root, self.root)
        toggle.button.place(relx=1.0, x=-12, y=12, anchor="ne")
        toggle.button.lift()

if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = App(root)
        root.mainloop()
    except Exception as e:
        logger.critical(f"Application crashed: {e}", exc_info=True)
        messagebox.showerror("Critical Error", f"Application crashed: {e}")
