# Production-Ready Playwright Framework with Page Object Model

A comprehensive, enterprise-level test automation framework built with Playwright and Python, following Page Object Model (POM) architecture with advanced reporting, logging, and configuration management.

## 🚀 To start tests, follow the steps below:

```bash
# Ensure that virtual env. is activated:
source .venv/bin/activate

# Install necessary Python packages:
python3 -m pip install -r requirements.txt

# To display Allure reports:
npm i -g allure-commandline

# Run tests as headed:
HEADLESS=0 SLOW_MO=100 python3 -m pytest -q -s
```

## 📋 Features

- **Page Object Model (POM)**: Clean separation of locators and test logic
- **BasePage Class**: Reusable methods for all page operations (click, fill, wait, etc.)
- **Playwright Integration**: Cross-browser support (Chromium, Firefox, WebKit)
- **Advanced Reporting**: Allure reporting with screenshots, traces, and videos
- **Retry Mechanism**: Built-in test retry logic for flaky tests
- **Comprehensive Logging**: Structured logging to console and file
- **Test Data Management**: JSON-based test data loading
- **Environment Configuration**: Support for dev, qa, staging, prod environments
- **Fixtures**: Pytest fixtures for browser, context, and page object initialization
- **Screenshot & Trace Collection**: Automatic screenshots and traces on test failure
- **Video Recording**: Optional video recording on test failure
- **Clean Architecture**: DRY principles, reusable components, maintainable codebase

## 📁 Folder Structure

```
framework/
├── pages/                    # Page Object Model classes
│   ├── __init__.py
│   ├── base_page.py         # Base class with common methods
│   ├── login_page.py        # Login page object
│   ├── home_page.py         # Home page object
│   └── dashboard_page.py    # Dashboard page object
├── tests/                    # Test files
│   ├── __init__.py
│   ├── test_login.py        # Login tests
│   ├── test_home.py         # Home page tests
│   └── test_registration.py # Registration tests
├── fixtures/                 # Pytest fixtures
├── utils/                    # Utility classes and functions
│   ├── __init__.py
│   ├── logger.py            # Logging utility
│   └── helpers.py           # Helper functions
├── test_data/               # JSON test data files
│   ├── login_data.json
│   └── registration_data.json
├── config/                  # Configuration files
├── reports/                 # Test reports directory
│   ├── allure-results/      # Allure report data
│   ├── screenshots/         # Failure screenshots
│   └── traces/              # Playwright traces
├── logs/                    # Log files
├── playwright.config.py     # Playwright configuration
├── conftest.py             # Pytest configuration and fixtures
├── pytest.ini              # Pytest settings
├── requirements.txt        # Python dependencies
├── .env.example            # Environment configuration example
└── README.md               # This file
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip package manager

### 1. Installation

```bash
# Navigate to framework directory
cd framework

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers
python3 -m playwright install chromium
```

### 2. Environment Setup

```bash
# Copy environment example
cp .env.example .env

# Edit .env as needed
```

### 3. Run Tests

#### All Tests
```bash
python3 -m pytest
```

#### Specific Test File
```bash
python3 -m pytest tests/test_login.py
```

#### Specific Test
```bash
python3 -m pytest tests/test_login.py::TestLogin::test_login_page_title
```

#### By Markers
```bash
# Run only smoke tests
python3 -m pytest -m smoke

# Run critical tests
python3 -m pytest -m critical

# Run regression tests
python3 -m pytest -m regression
```

#### Headed Mode (See Browser)
```bash
# With slow motion for observation
env HEADLESS=0 SLOW_MO=100 python3 -m pytest -q -s

# Without slow motion
env HEADLESS=0 python3 -m pytest -q
```

#### Verbose Output
```bash
python3 -m pytest -v -s
```

#### With Allure Reporting
```bash
# Run tests
python3 -m pytest

# Generate Allure report
allure serve reports/allure-results
```

## 📊 Test Reports

### Allure Report
```bash
# Generate and serve Allure report
allure serve reports/allure-results
```

### Screenshots and Videos
- Screenshots: `framework/reports/screenshots/`
- Videos: `framework/reports/videos/`
- Traces: `framework/reports/traces/`

### Logs
- Log file: `framework/logs/test_execution.log`

## 🏗️ Page Object Model Architecture

### BasePage Class
The `BasePage` class provides reusable methods:

```python
# Common methods available in all page objects
page.click(selector)                    # Click element
page.fill(selector, text)              # Fill input
page.get_text(selector)                # Get text
page.is_visible(selector)              # Check visibility
page.wait_for_element(selector)        # Wait for element
page.navigate(url)                     # Navigate to URL
page.take_screenshot(name)             # Take screenshot
```

### Creating Page Objects

```python
from pages.base_page import BasePage

class MyPage(BasePage):
    # Define locators as class variables
    BUTTON = "button.submit"
    INPUT = "input.email"
    
    # Define page-specific methods
    def click_button(self):
        self.click(self.BUTTON)
    
    def enter_email(self, email):
        self.fill(self.INPUT, email)
```

### Using in Tests

```python
def test_something(page, my_page):  # my_page comes from fixture
    my_page.navigate()
    my_page.enter_email("test@example.com")
    my_page.click_button()
    assert my_page.is_visible(my_page.BUTTON)
```

## 📝 Test Data Management

### JSON Test Data Files
Store test data in `test_data/` directory:

```json
{
  "valid_login": {
    "username": "admin",
    "password": "admin"
  },
  "invalid_login": {
    "username": "invalid",
    "password": "invalid"
  }
}
```

### Loading Test Data

```python
from utils.helpers import load_test_data_by_key

# Load single data set
credentials = load_test_data_by_key("login_data", "valid_login")

# Use in test
def test_login(login_page):
    login_page.login(credentials["username"], credentials["password"])
```

## 🔧 Configuration

### playwright.config.py
Configure timeouts, retries, browser settings:

```python
HEADLESS = False
SLOW_MO = 0
TIMEOUT = 30000
RETRIES = 2
SCREENSHOTS_ON_FAILURE = True
```

### Environment Variables (.env)
```
HEADLESS=False
SLOW_MO=0
TIMEOUT=30000
ENVIRONMENT=qa
BASE_URL=https://way2automation.com/way2auto_jquery/index.php
```

## 📚 Best Practices

1. **Keep locators in page classes only** - Never hardcode selectors in tests
2. **Use descriptive method names** - `click_login_button()` instead of `click_button()`
3. **Add logging** - Use `self.logger.info()` for important steps
4. **Use test data** - Store credentials and test data in JSON files
5. **Organize tests by feature** - Group related tests in classes with @allure decorators
6. **Use markers** - Tag tests with @pytest.mark for selective execution
7. **Add wait statements** - Always wait for elements with appropriate timeouts
8. **Take screenshots** - Capture screenshots for debugging on failure
9. **Write clear assertions** - Use descriptive assertion messages
10. **Follow naming conventions** - Use snake_case for methods, UPPERCASE for locators

## 🔍 Debugging

### Enable Detailed Logging
```bash
# Set log level to DEBUG
LOG_LEVEL=DEBUG pytest tests/test_login.py -s
```

### Run with Browser Visible
```bash
env HEADLESS=0 SLOW_MO=500 pytest tests/test_login.py -s
```

### View Generated Traces
```bash
npx playwright show-trace reports/traces/trace_name.zip
```

## 📦 Adding New Tests

### 1. Create Page Object
```python
# pages/new_page.py
from pages.base_page import BasePage

class NewPage(BasePage):
    LOCATOR = "selector"
    
    def action(self):
        self.click(self.LOCATOR)
```

### 2. Create Fixture (if needed)
Add to `conftest.py`:
```python
@pytest.fixture
def new_page(page) -> NewPage:
    return NewPage(page)
```

### 3. Create Test File
```python
# tests/test_new.py
import pytest
import allure

@allure.feature("Feature")
class TestNew:
    @pytest.mark.smoke
    def test_action(self, new_page):
        new_page.navigate()
        new_page.action()
        assert new_page.is_visible(new_page.LOCATOR)
```

## 🛠️ Troubleshooting

### Issue: Element not found
- Check selector in browser DevTools
- Add wait: `self.wait_for_element(selector)`
- Increase timeout: `timeout=60000`

### Issue: Test hangs
- Check for infinite loops
- Verify element presence before interaction
- Check network conditions

### Issue: Screenshots not captured
- Ensure `TAKE_SCREENSHOT = True` in config
- Check `reports/` directory permissions

## 📞 Support

For issues and questions:
1. Check logs in `logs/test_execution.log`
2. Review Allure reports in `reports/allure-results`
3. Check screenshots in `reports/screenshots/`

## 📄 License

This framework is provided as-is for educational and commercial use.

---

**Framework Version**: 1.0.0
**Last Updated**: 2024
**Compatible with**: Playwright 1.40+, Python 3.8+
