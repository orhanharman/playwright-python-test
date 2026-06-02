"""
Test suite for HomePage functionality.
Demonstrates navigation, menu interaction, and page assertions.
"""

import pytest
import allure
from utils.logger import Logger


logger = Logger(__name__).get_logger()


@allure.feature("Navigation")
@allure.story("Home Page")
class TestHomePage:
    """Home page test suite."""

    @pytest.mark.smoke
    @pytest.mark.critical
    @allure.title("Verify home page loads successfully")
    @allure.description("Test that the home page loads and logo is visible")
    def test_home_page_loads(self, page, home_page):
        """Test home page loads successfully."""
        home_page.navigate()
        
        with allure.step("Verify home page is loaded"):
            assert home_page.is_home_page_loaded(), "Home page should be loaded"
            logger.info("✓ Home page loaded successfully")

    @pytest.mark.smoke
    @allure.title("Verify home page title")
    @allure.description("Test that the home page displays the correct title")
    def test_home_page_title(self, page, home_page):
        """Test home page title."""
        home_page.navigate()
        title = home_page.get_page_title()
        
        with allure.step("Verify page title"):
            assert "Welcome to the Test Site" in title
            logger.info(f"✓ Home page title verified: {title}")

    @pytest.mark.regression
    @allure.title("Verify menu items are present")
    @allure.description("Test that menu items are present on the page")
    def test_menu_items_present(self, page, home_page):
        """Test menu items are present."""
        home_page.navigate()
        
        with allure.step("Get menu count"):
            menu_count = home_page.get_menu_count()
            assert menu_count > 0, "Menu items should be present"
            logger.info(f"✓ Menu items count: {menu_count}")

    @pytest.mark.regression
    @allure.title("Verify page URL")
    @allure.description("Test that the home page has the correct URL")
    def test_home_page_url(self, page, home_page):
        """Test home page URL."""
        home_page.navigate()
        url = home_page.get_page_url()
        
        with allure.step("Verify page URL"):
            assert "way2automation" in url.lower()
            logger.info(f"✓ Home page URL verified: {url}")
