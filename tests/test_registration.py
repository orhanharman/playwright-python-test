"""
Test suite for Registration functionality.
Demonstrates test data usage and form interactions using POM.
"""

import pytest
import allure
from utils.helpers import load_test_data_by_key
from utils.logger import Logger


logger = Logger(__name__).get_logger()


@allure.feature("User Management")
@allure.story("Registration")
class TestRegistration:
    """Registration test suite."""

    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("Complete user registration with valid data")
    @allure.description("Test complete registration flow with test data from JSON")
    def test_complete_registration_form(self, registration_page):
        """Test complete registration form submission."""
        # Load test data
        test_data = load_test_data_by_key("registration_data", "test_registration")
        
        registration_page.navigate()
        
        with allure.step("Verify registration form is visible"):
            assert registration_page.is_registration_form_visible()
            logger.info("✓ Registration form is visible")
        
        with allure.step("Fill registration form"):
            registration_page.register(
                name=test_data["name"],
                phone=test_data["phone"],
                email=test_data["email"],
                country=test_data["country"],
                city=test_data["city"],
                username=test_data["username"],
                password=test_data["password"]
            )
            logger.info(f"✓ Registration form filled for: {test_data['name']}")
        
        with allure.step("Verify form submission"):
            assert registration_page.is_form_submitted()
            logger.info("✓ Registration form submitted successfully")

    @pytest.mark.smoke
    @allure.title("Verify registration form is visible")
    @allure.description("Test that the registration form elements are visible")
    def test_registration_form_visible(self, registration_page):
        """Test registration form visibility."""
        registration_page.navigate()
        
        with allure.step("Check registration form visibility"):
            assert registration_page.is_registration_form_visible()
            logger.info("✓ Registration form is visible")

    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("Verify page title validation")
    @allure.description("Test that the page displays the correct title")
    def test_page_title_validation(self, registration_page):
        """Test page title validation."""
        registration_page.navigate()
        title = registration_page.page.title()
        
        with allure.step("Verify page title"):
            assert title == "Welcome to the Test Site"
            logger.info(f"✓ Page title is correct: {title}")

    @pytest.mark.regression
    @allure.title("Verify page URL validation")
    @allure.description("Test that the page URL contains expected domain")
    def test_page_url_validation(self, registration_page):
        """Test page URL validation."""
        registration_page.navigate()
        url = registration_page.page.url
        
        with allure.step("Verify page URL"):
            assert "way2automation" in url.lower()
            logger.info(f"✓ Page URL is correct: {url}")
