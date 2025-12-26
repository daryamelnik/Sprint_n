# Yandex Routes Automated UI Test Project

Automated UI test project for the training service "Яндекс.Маршруты" (Yandex Routes).

**Target application:** https://ez-route.stand.praktikum-services.ru/

## Tech Stack

- Python 3.8+
- Selenium WebDriver (Chrome)
- Pytest
- Allure for reporting
- Page Object Model design pattern

## Project Structure

```
sprint_n/
├── pages/              # Page Object classes
│   ├── base_page.py
│   ├── main_page.py
│   ├── taxi_order_page.py
│   ├── taxi_windows.py
│   └── drive_pages.py
├── tests/              # Test modules
│   ├── test_route_rendering.py
│   ├── test_route_selection_block.py
│   ├── test_preparing_taxi_order.py
│   ├── test_taxi_tariff_ordering.py
│   └── test_full_taxi_flow.py
├── data/               # Test data
│   ├── addresses.py
│   ├── tariffs.py
│   └── texts.py
└── conftest.py         # Pytest fixtures
pytest.ini              # Pytest configuration
requirements.txt        # Python dependencies
README.md              # This file
```

## Installation

### Prerequisites

- Python 3.8 or higher
- Google Chrome browser
- pip package manager

### Setup

1. Clone or download the project

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install Allure command-line tool (optional, for viewing reports):

**macOS (Homebrew):**
```bash
brew install allure
```

**Windows (Scoop):**
```bash
scoop install allure
```

**Linux:**
Download from https://github.com/allure-framework/allure2/releases

## Running Tests

### Run all tests:
```bash
pytest
```

### Run specific test module:
```bash
pytest sprint_n/tests/test_route_rendering.py
```

### Run specific test class:
```bash
pytest sprint_n/tests/test_preparing_taxi_order.py::TestPreparingTaxiOrder
```

### Run specific test:
```bash
pytest sprint_n/tests/test_route_rendering.py::TestRouteRendering::test_two_route_points_displayed
```

### Run tests with verbose output:
```bash
pytest -v
```

### Run tests in parallel (requires pytest-xdist):
```bash
pip install pytest-xdist
pytest -n auto
```

## Generating Allure Reports

### Step 1: Run tests (this generates allure-results/)
```bash
pytest
```

### Step 2: Generate HTML report from results
```bash
allure generate allure-results -o allure-report --clean
```

### Step 3: Open the report in browser
```bash
allure open allure-report
```

### Quick command (generate and open in one step):
```bash
allure serve allure-results
```

## Test Coverage

### 1. Route Rendering (Отрисовка маршрута)
- Verifies two route points are displayed on map for different addresses

### 2. Route Selection Block (Отрисовка блока с выбором маршрута)
- Route selection block displays for different addresses
- Shows "Авто Бесплатно В пути 0 мин." for same address

### 3. Preparing Taxi Order (Подготовка к заказу такси)
- Switching between route types (Оптимальный, Быстрый, Свой)
- Movement types activation
- Button enablement verification

### 4. Taxi Tariff Ordering (Заказ тарифа Такси)
- All 6 tariffs displayed with one active by default
- Tariff tooltips show correct descriptions
- All required fields are visible

### 5. Full Taxi Flow (Сценарий заказа тарифа Такси)
- Complete end-to-end taxi ordering flow
- Waiting window verification
- Completed order window verification
- Details window verification
- Order cancellation

## Known Issues

Tests marked with `@pytest.mark.xfail` are expected to fail due to known bugs in the application. These tests reflect the specification (ТЗ), not the current buggy behavior.

## Test Data

All test data is stored in `sprint_n/data/`:
- `addresses.py` - Predefined test addresses
- `tariffs.py` - Tariff names and descriptions
- `texts.py` - UI text constants

## Configuration

- Base URL: https://ez-route.stand.praktikum-services.ru/
- Browser: Chrome (maximized window)
- Timeout: 10 seconds (default explicit wait)
- No implicit waits used

## Best Practices

- Tests use explicit waits (no `time.sleep()`)
- Page Object Model for maintainability
- No hardcoded locators in tests
- Tests are independent and can run in any order
- Allure steps for detailed reporting
- Screenshots attached on test failure

## Troubleshooting

### ChromeDriver issues:
The project uses `webdriver-manager` which automatically downloads the correct ChromeDriver version. If you encounter issues, try:
```bash
pip install --upgrade webdriver-manager
```

### Import errors:
Make sure you're running pytest from the project root directory where `pytest.ini` is located.

### Test failures:
Check the Allure report or pytest output for detailed error messages and screenshots.

## Pushing Reports to Separate Repository

To push only the `allure-report/` folder to a separate repository:

1. Generate the report:
```bash
pytest
allure generate allure-results -o allure-report --clean
```

2. Initialize a new git repository in the report folder:
```bash
cd allure-report
git init
git add .
git commit -m "Add test report"
git remote add origin <your-report-repo-url>
git push -u origin main
```

## Contact

For questions or issues, please refer to the project documentation or contact the QA team.
