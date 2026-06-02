"""
Helper utilities for common Playwright operations.
Includes screenshot, trace attachment, wait helpers, and data loading functions.
"""

import json
from pathlib import Path
from datetime import datetime
import allure
from playwright.sync_api import Page
from utils.logger import Logger

# Try to import config, fallback to defaults
try:
    import playwright_config as config
except ImportError:
    class Config:
        TAKE_SCREENSHOT = True
        SCREENSHOTS_ON_FAILURE = True
        SCREENSHOT_DIR = Path(__file__).parent.parent / "reports" / "screenshots"
        TEST_DATA_DIR = Path(__file__).parent.parent / "test_data"
        TIMEOUT = 30000
        RETRIES = 2
        RETRY_INTERVAL = 1000
    config = Config()


logger = Logger(__name__).get_logger()


def take_screenshot(page: Page, name: str = None) -> Path:
    """
    Take a screenshot and save it to the reports directory.
    
    Args:
        page: Playwright page object
        name: Optional name for the screenshot
    
    Returns:
        Path to the saved screenshot
    """
    if not config.TAKE_SCREENSHOT:
        return None
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_name = f"{name}_{timestamp}.png" if name else f"screenshot_{timestamp}.png"
    screenshot_path = config.SCREENSHOT_DIR / screenshot_name
    
    page.screenshot(path=str(screenshot_path), full_page=True)
    logger.info(f"Screenshot saved: {screenshot_path}")
    
    return screenshot_path


def attach_trace(trace_path: Path):
    """
    Attach trace file to Allure report.
    
    Args:
        trace_path: Path to the trace file
    """
    try:
        if trace_path.exists():
            with open(trace_path, "rb") as f:
                allure.attach(
                    f.read(),
                    name="trace",
                    attachment_type=allure.attachment_type.ZIP
                )
                logger.info(f"Trace attached to Allure: {trace_path}")
    except Exception as e:
        logger.warning(f"Failed to attach trace: {e}")


def load_test_data(file_name: str) -> dict:
    """
    Load test data from JSON file.
    
    Args:
        file_name: Name of the JSON file in test_data directory
    
    Returns:
        Dictionary with test data
    """
    test_data_path = config.TEST_DATA_DIR / f"{file_name}.json"
    
    try:
        with open(test_data_path, "r") as f:
            data = json.load(f)
            logger.info(f"Test data loaded: {test_data_path}")
            return data
    except FileNotFoundError:
        logger.error(f"Test data file not found: {test_data_path}")
        raise
    except json.JSONDecodeError as e:
        logger.error(f"Invalid JSON in test data file: {test_data_path} - {e}")
        raise


def load_test_data_by_key(file_name: str, key: str):
    """
    Load specific test data by key from JSON file.
    
    Args:
        file_name: Name of the JSON file
        key: Key to retrieve from the JSON
    
    Returns:
        Value associated with the key
    """
    data = load_test_data(file_name)
    return data.get(key)


def retry_action(action_func, max_retries: int = config.RETRIES, delay_ms: int = config.RETRY_INTERVAL):
    """
    Retry an action with specified delays.
    
    Args:
        action_func: Function to retry
        max_retries: Maximum number of retries
        delay_ms: Delay between retries in milliseconds
    
    Returns:
        Result of the action
    """
    import time
    
    for attempt in range(max_retries):
        try:
            return action_func()
        except Exception as e:
            if attempt < max_retries - 1:
                logger.warning(f"Action failed (attempt {attempt + 1}/{max_retries}), retrying in {delay_ms}ms: {e}")
                time.sleep(delay_ms / 1000)
            else:
                logger.error(f"Action failed after {max_retries} attempts: {e}")
                raise


def wait_for_condition(condition_func, timeout_ms: int = config.TIMEOUT, poll_interval_ms: int = 100):
    """
    Wait for a condition to be true with polling.
    
    Args:
        condition_func: Function that returns True when condition is met
        timeout_ms: Timeout in milliseconds
        poll_interval_ms: Poll interval in milliseconds
    
    Returns:
        True if condition is met within timeout
    """
    import time
    
    start_time = time.time()
    timeout_sec = timeout_ms / 1000
    poll_interval_sec = poll_interval_ms / 1000
    
    while time.time() - start_time < timeout_sec:
        try:
            if condition_func():
                return True
        except Exception:
            pass
        time.sleep(poll_interval_sec)
    
    return False
