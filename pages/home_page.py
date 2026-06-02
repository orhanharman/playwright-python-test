"""
HomePage - Page Object for home page functionality.
Contains all home page related locators and methods.
"""

from pages.base_page import BasePage


class HomePage(BasePage):
    """Home page object with locators and methods."""

    # Locators
    PAGE_TITLE = "title"
    LOGO = "a img[alt='Way2automation']"
    MENU_ITEMS = "a"
    INTERACTION_MENU = "a:text-is('Interaction')"
    WIDGET_MENU = "a:text-is('Widget')"
    DYNAMIC_ELEMENTS_MENU = "a:text-is('Dynamic Elements')"
    FRAMES_WINDOWS_MENU = "a:text-is('Frames and Windows')"

    # Methods
    def is_home_page_loaded(self) -> bool:
        """
        Check if home page is loaded.
        
        Returns:
            True if home page is loaded
        """
        self.logger.info("Checking if home page is loaded")
        return self.is_visible(self.LOGO)

    def get_page_title(self) -> str:
        """
        Get home page title.
        
        Returns:
            Page title
        """
        return super().get_page_title()

    def click_interaction_menu(self):
        """Click on Interaction menu."""
        self.logger.info("Clicking Interaction menu")
        self.click(self.INTERACTION_MENU)

    def click_widget_menu(self):
        """Click on Widget menu."""
        self.logger.info("Clicking Widget menu")
        self.click(self.WIDGET_MENU)

    def click_dynamic_elements_menu(self):
        """Click on Dynamic Elements menu."""
        self.logger.info("Clicking Dynamic Elements menu")
        self.click(self.DYNAMIC_ELEMENTS_MENU)

    def click_frames_windows_menu(self):
        """Click on Frames and Windows menu."""
        self.logger.info("Clicking Frames and Windows menu")
        self.click(self.FRAMES_WINDOWS_MENU)

    def get_menu_count(self) -> int:
        """
        Get count of menu items.
        
        Returns:
            Number of menu items
        """
        return self.count_elements(self.MENU_ITEMS)

    def scroll_to_menu(self, menu_text: str):
        """
        Scroll to specific menu item.
        
        Args:
            menu_text: Text of menu item to scroll to
        """
        selector = f"a:text-is('{menu_text}')"
        self.scroll_to_element(selector)
