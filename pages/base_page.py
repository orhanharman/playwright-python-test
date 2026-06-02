"""
BasePage class providing common page methods and locator management.
All page objects inherit from this class to ensure consistency.
"""

from playwright.sync_api import Page, Locator
from typing import List, Optional
import time
from utils.logger import Logger

# Try to import config, fallback to defaults
try:
    import playwright_config as config
except ImportError:
    class Config:
        BASE_URL = "https://way2automation.com/way2auto_jquery/index.php"
        TIMEOUT = 30000
        NAVIGATION_TIMEOUT = 30000
    config = Config()


class BasePage:
    """Base page class with common methods for all page objects."""

    def __init__(self, page: Page):
        """
        Initialize BasePage with a page object.
        
        Args:
            page: Playwright page object
        """
        self.page = page
        self.logger = Logger(self.__class__.__name__).get_logger()

    def navigate(self, url: str = None):
        """
        Navigate to a URL.
        
        Args:
            url: URL to navigate to. If None, uses BASE_URL from config.
        """
        target_url = url or config.BASE_URL
        self.logger.info(f"Navigating to: {target_url}")
        self.page.goto(target_url, timeout=config.NAVIGATION_TIMEOUT)

    def click(self, selector: str, timeout: int = config.TIMEOUT):
        """
        Click on an element.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Clicking on: {selector}")
            self.page.locator(selector).click(timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to click on {selector}: {e}")
            raise

    def fill(self, selector: str, text: str, timeout: int = config.TIMEOUT):
        """
        Fill input field with text.
        
        Args:
            selector: CSS or XPath selector
            text: Text to fill
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Filling {selector} with: {text}")
            self.page.locator(selector).fill(text, timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to fill {selector}: {e}")
            raise

    def type(self, selector: str, text: str, delay: int = 50, timeout: int = config.TIMEOUT):
        """
        Type text character by character with optional delay.
        
        Args:
            selector: CSS or XPath selector
            text: Text to type
            delay: Delay between characters in milliseconds
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Typing in {selector}: {text}")
            self.page.locator(selector).type(text, delay=delay, timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to type in {selector}: {e}")
            raise

    def select_option(self, selector: str, value: str, timeout: int = config.TIMEOUT):
        """
        Select an option from a dropdown.
        
        Args:
            selector: CSS or XPath selector for select element
            value: Value or text of option to select
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Selecting '{value}' from {selector}")
            self.page.locator(selector).select_option(value, timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to select option {value} from {selector}: {e}")
            raise

    def get_text(self, selector: str, timeout: int = config.TIMEOUT) -> str:
        """
        Get text content of an element.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        
        Returns:
            Text content of the element
        """
        try:
            self.logger.info(f"Getting text from: {selector}")
            text = self.page.locator(selector).text_content(timeout=timeout)
            return text if text else ""
        except Exception as e:
            self.logger.error(f"Failed to get text from {selector}: {e}")
            raise

    def get_attribute(self, selector: str, attribute: str, timeout: int = config.TIMEOUT) -> str:
        """
        Get attribute value of an element.
        
        Args:
            selector: CSS or XPath selector
            attribute: Attribute name to retrieve
            timeout: Timeout in milliseconds
        
        Returns:
            Attribute value
        """
        try:
            self.logger.info(f"Getting attribute '{attribute}' from: {selector}")
            value = self.page.locator(selector).get_attribute(attribute, timeout=timeout)
            return value if value else ""
        except Exception as e:
            self.logger.error(f"Failed to get attribute from {selector}: {e}")
            raise

    def is_visible(self, selector: str, timeout: int = config.TIMEOUT) -> bool:
        """
        Check if element is visible.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        
        Returns:
            True if element is visible, False otherwise
        """
        try:
            self.logger.info(f"Checking visibility: {selector}")
            return self.page.locator(selector).is_visible(timeout=timeout)
        except Exception as e:
            self.logger.warning(f"Element not visible {selector}: {e}")
            return False

    def is_enabled(self, selector: str, timeout: int = config.TIMEOUT) -> bool:
        """
        Check if element is enabled.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        
        Returns:
            True if element is enabled, False otherwise
        """
        try:
            self.logger.info(f"Checking if enabled: {selector}")
            return self.page.locator(selector).is_enabled(timeout=timeout)
        except Exception as e:
            self.logger.warning(f"Element not enabled {selector}: {e}")
            return False

    def is_checked(self, selector: str, timeout: int = config.TIMEOUT) -> bool:
        """
        Check if element is checked (for checkboxes/radio buttons).
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        
        Returns:
            True if element is checked, False otherwise
        """
        try:
            self.logger.info(f"Checking if checked: {selector}")
            return self.page.locator(selector).is_checked(timeout=timeout)
        except Exception as e:
            self.logger.warning(f"Failed to check element {selector}: {e}")
            return False

    def wait_for_element(self, selector: str, timeout: int = config.TIMEOUT, state: str = "visible"):
        """
        Wait for element to reach a specific state.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
            state: "visible", "hidden", "attached", "detached"
        """
        try:
            self.logger.info(f"Waiting for element {state}: {selector}")
            self.page.locator(selector).wait_for(state=state, timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to wait for element {selector}: {e}")
            raise

    def wait_for_navigation(self, timeout: int = config.NAVIGATION_TIMEOUT):
        """
        Wait for navigation to complete.
        
        Args:
            timeout: Timeout in milliseconds
        """
        self.logger.info("Waiting for navigation...")
        self.page.wait_for_load_state("networkidle", timeout=timeout)

    def take_screenshot(self, name: str = None):
        """
        Take a screenshot of the page.
        
        Args:
            name: Optional name for the screenshot
        """
        from utils.helpers import take_screenshot
        return take_screenshot(self.page, name)

    def get_page_title(self) -> str:
        """
        Get the page title.
        
        Returns:
            Page title
        """
        title = self.page.title()
        self.logger.info(f"Page title: {title}")
        return title

    def get_page_url(self) -> str:
        """
        Get the current page URL.
        
        Returns:
            Current page URL
        """
        url = self.page.url
        self.logger.info(f"Current URL: {url}")
        return url

    def count_elements(self, selector: str) -> int:
        """
        Count number of elements matching selector.
        
        Args:
            selector: CSS or XPath selector
        
        Returns:
            Number of elements found
        """
        count = self.page.locator(selector).count()
        self.logger.info(f"Found {count} elements: {selector}")
        return count

    def scroll_to_element(self, selector: str, timeout: int = config.TIMEOUT):
        """
        Scroll to element.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Scrolling to: {selector}")
            self.page.locator(selector).scroll_into_view_if_needed(timeout=timeout)
        except Exception as e:
            self.logger.error(f"Failed to scroll to {selector}: {e}")
            raise

    def switch_to_frame(self, selector: str):
        """
        Switch to iframe.
        
        Args:
            selector: CSS or XPath selector for iframe
        """
        try:
            self.logger.info(f"Switching to frame: {selector}")
            self.page.frame_locator(selector)
        except Exception as e:
            self.logger.error(f"Failed to switch to frame {selector}: {e}")
            raise

    def wait_and_click(self, selector: str, timeout: int = config.TIMEOUT):
        """
        Wait for element to be visible and click.
        
        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Waiting and clicking: {selector}")
            self.wait_for_element(selector, timeout)
            self.click(selector, timeout)
        except Exception as e:
            self.logger.error(f"Failed to wait and click {selector}: {e}")
            raise

    def wait_and_fill(self, selector: str, text: str, timeout: int = config.TIMEOUT):
        """
        Wait for element to be visible and fill with text.
        
        Args:
            selector: CSS or XPath selector
            text: Text to fill
            timeout: Timeout in milliseconds
        """
        try:
            self.logger.info(f"Waiting and filling: {selector}")
            self.wait_for_element(selector, timeout)
            self.fill(selector, text, timeout)
        except Exception as e:
            self.logger.error(f"Failed to wait and fill {selector}: {e}")
            raise
