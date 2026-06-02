"""
Playwright configuration for cross-browser testing with retries and reporting.
Production-ready setup with Allure reporting and trace collection.
"""

from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).parent

# Browser configuration
HEADLESS = False
SLOW_MO = 0
BROWSER = "chromium"

# Timeout settings (milliseconds)
TIMEOUT = 30000
NAVIGATION_TIMEOUT = 30000

# Retry configuration
RETRIES = 2
RETRY_INTERVAL = 1000  # milliseconds

# Screenshot and trace settings
SCREENSHOTS_ON_FAILURE = True
TAKE_SCREENSHOT = True
TRACES_ON_FAILURE = True
VIDEO_ON_FAILURE = True

# Paths
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"
SCREENSHOT_DIR = BASE_DIR / "reports/screenshots"
TRACE_DIR = BASE_DIR / "reports/traces"
VIDEO_DIR = BASE_DIR / "reports/videos"

# Create directories if they don't exist
for directory in [REPORTS_DIR, LOGS_DIR, SCREENSHOT_DIR, TRACE_DIR, VIDEO_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Allure configuration
ALLURE_REPORT_DIR = REPORTS_DIR / "allure-results"
ALLURE_REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Logging configuration
LOG_LEVEL = "INFO"
LOG_FILE = LOGS_DIR / "test_execution.log"

# Test data directory
TEST_DATA_DIR = BASE_DIR / "test_data"

# Environment configuration
ENVIRONMENT = "qa"  # dev, qa, staging, prod
BASE_URL_MAP = {
    "dev": "https://way2automation.com/way2auto_jquery/index.php",
    "qa": "https://way2automation.com/way2auto_jquery/index.php",
    "staging": "https://way2automation.com/way2auto_jquery/index.php",
    "prod": "https://way2automation.com/way2auto_jquery/index.php",
}

BASE_URL = BASE_URL_MAP.get(ENVIRONMENT)

# API configuration
API_TIMEOUT = 10000
MAX_RETRIES = 3
