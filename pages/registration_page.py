"""
RegistrationPage - Page Object for registration form.
Contains all registration-related locators and methods.
"""

from pages.base_page import BasePage


class RegistrationPage(BasePage):
    """Registration page object with locators and methods."""

    # Locators - using flexible selector that finds form with name input
    REGISTRATION_FORM = "form:has(input[name='name'])"
    NAME_INPUT = "form:has(input[name='name']) input[name='name']"
    PHONE_INPUT = "form:has(input[name='name']) input[name='phone']"
    EMAIL_INPUT = "form:has(input[name='name']) input[name='email']"
    COUNTRY_SELECT = "form:has(input[name='name']) select[name='country']"
    CITY_INPUT = "form:has(input[name='name']) input[name='city']"
    USERNAME_INPUT = "form:has(input[name='name']) input[name='username']"
    PASSWORD_INPUT = "form:has(input[name='name']) input[name='password']"
    SUBMIT_BUTTON = "form:has(input[name='name']) input[type='submit']"
    ERROR_MESSAGE = "#alert"
    SUCCESS_INDICATOR = "#alert"

    # Methods
    def is_registration_form_visible(self) -> bool:
        """
        Check if registration form is visible.
        
        Returns:
            True if registration form is visible
        """
        return self.is_visible(self.REGISTRATION_FORM)

    def register(self, name: str, phone: str, email: str, country: str, city: str, username: str, password: str):
        """
        Fill and submit registration form.
        
        Args:
            name: Full name
            phone: Phone number
            email: Email address
            country: Country name
            city: City name
            username: Username
            password: Password
        """
        self.logger.info(f"Registering user: {name}")
        
        self.wait_and_fill(self.NAME_INPUT, name)
        self.wait_and_fill(self.PHONE_INPUT, phone)
        self.wait_and_fill(self.EMAIL_INPUT, email)
        self.wait_for_element(self.COUNTRY_SELECT)
        self.select_option(self.COUNTRY_SELECT, country)
        self.wait_and_fill(self.CITY_INPUT, city)
        self.wait_and_fill(self.USERNAME_INPUT, username)
        self.wait_and_fill(self.PASSWORD_INPUT, password)
        
        self.logger.info("Submitting registration form")
        self.click(self.SUBMIT_BUTTON)
        self.page.wait_for_timeout(2000)

    def get_error_message(self) -> str:
        """
        Get registration error message.
        
        Returns:
            Error message text
        """
        if self.is_visible(self.ERROR_MESSAGE):
            return self.get_text(self.ERROR_MESSAGE)
        return ""

    def is_form_submitted(self) -> bool:
        """
        Check if form was successfully submitted.
        
        Returns:
            True if page title is still visible (form submitted)
        """
        return "Welcome to the Test Site" in self.get_page_title()

    def is_submit_button_enabled(self) -> bool:
        """
        Check if submit button is enabled.
        
        Returns:
            True if submit button is enabled
        """
        return self.is_enabled(self.SUBMIT_BUTTON)
