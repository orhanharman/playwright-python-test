"""
Test suite for LoginPage functionality.
Demonstrates POM usage with fixtures, test data, and retries.
"""

import pytest
import allure
from utils.helpers import load_test_data_by_key
from utils.logger import Logger


logger = Logger(__name__).get_logger()


@allure.feature("Authentication")
@allure.story("Login")
class TestLogin:
    """Login test suite."""

    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("Verify page title on login page")
    @allure.description("Test that the login page displays the correct title")
    def test_login_page_title(self, page, login_page):
        """Test login page title."""
        login_page.navigate()
        title = login_page.get_page_title()
        
        with allure.step("Verify page title"):
            assert "Welcome to the Test Site" in title
            logger.info(f"✓ Page title verified: {title}")

    @pytest.mark.smoke
    @allure.title("Verify login page loads successfully")
    @allure.description("Test that the login page loads and is accessible")
    def test_login_page_loads(self, page, login_page):
        """Test login page loads."""
        login_page.navigate()
        
        with allure.step("Check page URL"):
            url = login_page.get_page_url()
            assert "way2automation" in url.lower()
            logger.info(f"✓ Login page loaded: {url}")

    @pytest.mark.regression
    @allure.title("Verify page URL is correct")
    @allure.description("Test that the login page has the correct URL")
    def test_login_page_url(self, page, login_page):
        """Test login page URL."""
        login_page.navigate()
        url = login_page.get_page_url()
        
        with allure.step("Verify page URL"):
            assert "way2automation" in url.lower()
            logger.info(f"✓ Page URL verified: {url}")

    @pytest.mark.smoke
    @allure.title("Verify page is navigable")
    @allure.description("Test that the page is navigable and responsive")
    def test_page_navigation(self, page, login_page):
        """Test page navigation."""
        login_page.navigate()
        
        with allure.step("Verify page loaded"):
            title = page.title()
            assert len(title) > 0
            logger.info(f"✓ Page is navigable, title: {title}")

    @pytest.mark.regression
    @allure.title("Verify page has content")
    @allure.description("Test that the page has loaded content")
    def test_page_has_content(self, page, login_page):
        """Test page has content."""
        login_page.navigate()
        
        with allure.step("Check page content"):
            content = page.content()
            assert len(content) > 100
            logger.info(f"✓ Page has content, length: {len(content)}")

