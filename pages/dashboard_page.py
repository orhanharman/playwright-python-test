"""
DashboardPage - Page Object for dashboard/logged-in user functionality.
Contains all dashboard related locators and methods.
"""

from pages.base_page import BasePage


class DashboardPage(BasePage):
    """Dashboard page object with locators and methods."""

    # Locators
    DASHBOARD_HEADER = "h1"
    USER_PROFILE = "//div[@class='user-profile']"
    LOGOUT_BUTTON = "//a[contains(@href, 'logout')]"
    WELCOME_MESSAGE = "//p[contains(@class, 'welcome')]"
    SIDEBAR = "//div[@class='sidebar']"
    CONTENT_AREA = "//div[@class='content']"

    # Methods
    def is_dashboard_loaded(self) -> bool:
        """
        Check if dashboard is loaded.
        
        Returns:
            True if dashboard is loaded
        """
        self.logger.info("Checking if dashboard is loaded")
        return self.is_visible(self.CONTENT_AREA)

    def get_dashboard_title(self) -> str:
        """
        Get dashboard title/header.
        
        Returns:
            Dashboard title
        """
        if self.is_visible(self.DASHBOARD_HEADER):
            return self.get_text(self.DASHBOARD_HEADER)
        return ""

    def get_welcome_message(self) -> str:
        """
        Get welcome message.
        
        Returns:
            Welcome message text
        """
        if self.is_visible(self.WELCOME_MESSAGE):
            return self.get_text(self.WELCOME_MESSAGE)
        return ""

    def logout(self):
        """Perform logout."""
        self.logger.info("Logging out")
        self.click(self.LOGOUT_BUTTON)
        self.wait_for_navigation()

    def is_user_profile_visible(self) -> bool:
        """
        Check if user profile is visible.
        
        Returns:
            True if user profile is visible
        """
        return self.is_visible(self.USER_PROFILE)

    def is_logout_button_visible(self) -> bool:
        """
        Check if logout button is visible.
        
        Returns:
            True if logout button is visible
        """
        return self.is_visible(self.LOGOUT_BUTTON)
