"""
LoginPage - Page Object for login functionality.
Contains all login-related locators and methods.
"""

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Login page object with locators and methods."""

    # Locators - using more specific selectors for the login form modal
    LOGIN_FORM = "form.ajaxlogin"
    USERNAME_INPUT = "form.ajaxlogin input[name='username']"
    PASSWORD_INPUT = "form.ajaxlogin input[name='password']"
    LOGIN_BUTTON = "form.ajaxlogin input[type='submit']"
    ERROR_MESSAGE = "#alert1"
    PAGE_TITLE = "h3"

    # Methods
    def login(self, username: str, password: str):
        """
        Perform login action.
        
        Args:
            username: Username to enter
            password: Password to enter
        """
        self.logger.info(f"Logging in with username: {username}")
        self.wait_and_fill(self.USERNAME_INPUT, username)
        self.wait_and_fill(self.PASSWORD_INPUT, password)
        self.wait_and_click(self.LOGIN_BUTTON)
        self.wait_for_navigation()

    def get_error_message(self) -> str:
        """
        Get login error message.
        
        Returns:
            Error message text
        """
        if self.is_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def is_login_form_visible(self) -> bool:
        """
        Check if login form is visible.
        
        Returns:
            True if login form is visible
        """
        return self.is_visible(self.LOGIN_FORM)

    def is_login_button_enabled(self) -> bool:
        """
        Check if login button is enabled.
        
        Returns:
            True if login button is enabled
        """
        return self.is_enabled(self.LOGIN_BUTTON)
