"""
Pytest configuration and fixtures for Playwright tests.
Handles browser setup, page initialization, and Allure reporting.
"""

import pytest
from pathlib import Path
import sys
import allure
from datetime import datetime

# Add framework to path
sys.path.insert(0, str(Path(__file__).parent))

from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
from utils.logger import Logger
from utils.helpers import take_screenshot, attach_trace
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.dashboard_page import DashboardPage
from pages.registration_page import RegistrationPage

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

try:
    import playwright_config as config
except ImportError:
    # Fallback - create a simple config object
    class Config:
        HEADLESS = False
        SLOW_MO = 0
        TIMEOUT = 30000
        NAVIGATION_TIMEOUT = 30000
        SCREENSHOTS_ON_FAILURE = True
        VIDEO_ON_FAILURE = True
        VIDEO_DIR = Path(__file__).parent / "reports" / "videos"
        SCREENSHOT_DIR = Path(__file__).parent / "reports" / "screenshots"
        TRACE_DIR = Path(__file__).parent / "reports" / "traces"
    config = Config()


logger = Logger(__name__).get_logger()


@pytest.fixture(scope="session")
def browser_context():
    """
    Session-scoped fixture for browser context.
    Launches browser once per test session.
    """
    playwright_instance = sync_playwright().start()
    browser = playwright_instance.chromium.launch(
        headless=config.HEADLESS,
        slow_mo=config.SLOW_MO
    )
    yield browser
    browser.close()
    playwright_instance.stop()


@pytest.fixture
def context(browser_context):
    """
    Function-scoped fixture for browser context.
    Creates a new context for each test.
    """
    context = browser_context.new_context(
        record_video_dir=str(config.VIDEO_DIR) if config.VIDEO_ON_FAILURE else None,
        record_har_path=None,
    )
    context.tracing.start(
        screenshots=True,
        snapshots=True,
        sources=True
    )
    yield context
    context.tracing.stop(path=str(config.TRACE_DIR / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"))
    context.close()


@pytest.fixture
def page(context) -> Page:
    """
    Function-scoped fixture for page object.
    Creates a new page for each test.
    """
    page = context.new_page()
    page.set_default_timeout(config.TIMEOUT)
    page.set_default_navigation_timeout(config.NAVIGATION_TIMEOUT)
    yield page
    
    # Take screenshot on failure
    if hasattr(pytest, "current_test_failed") or page.context.browser is None:
        if config.SCREENSHOTS_ON_FAILURE:
            screenshot_path = take_screenshot(page, "failure")
            logger.info(f"Screenshot taken: {screenshot_path}")
    
    page.close()


@pytest.fixture
def login_page(page) -> LoginPage:
    """LoginPage fixture with page object initialized."""
    return LoginPage(page)


@pytest.fixture
def home_page(page) -> HomePage:
    """HomePage fixture with page object initialized."""
    return HomePage(page)


@pytest.fixture
def dashboard_page(page) -> DashboardPage:
    """DashboardPage fixture with page object initialized."""
    return DashboardPage(page)


@pytest.fixture
def registration_page(page) -> RegistrationPage:
    """RegistrationPage fixture with page object initialized."""
    return RegistrationPage(page)


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to capture test result and take screenshots on failure.
    Integrates with Allure reporting.
    """
    outcome = yield
    rep = outcome.get_result()
    
    if rep.failed:
        if hasattr(item, "funcargs") and "page" in item.funcargs:
            page = item.funcargs["page"]
            if config.SCREENSHOTS_ON_FAILURE:
                screenshot_path = take_screenshot(page, item.name)
                with open(screenshot_path, "rb") as f:
                    allure.attach(f.read(), name="failure_screenshot", attachment_type=allure.attachment_type.PNG)
                logger.error(f"Test failed. Screenshot: {screenshot_path}")


@pytest.fixture(autouse=True)
def test_logger(request):
    """Auto-use fixture to log test start and end."""
    logger.info(f"{'='*60}")
    logger.info(f"Starting test: {request.node.name}")
    logger.info(f"{'='*60}")
    
    yield
    
    logger.info(f"{'='*60}")
    logger.info(f"Finished test: {request.node.name}")
    logger.info(f"{'='*60}")


def pytest_configure(config):
    """Configure pytest with Allure markers."""
    config.addinivalue_line("markers", "smoke: Mark test as smoke test")
    config.addinivalue_line("markers", "regression: Mark test as regression test")
    config.addinivalue_line("markers", "critical: Mark test as critical")
