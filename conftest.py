import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import allure
from pages.main_page import MainPage
from data.addresses import ADDRESS_FROM, ADDRESS_TO


BASE_URL = "https://ez-route.stand.praktikum-services.ru/"


@pytest.fixture(scope="function")
def driver():
    """Fixture for Chrome WebDriver setup and teardown"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.implicitly_wait(0)

    yield driver

    allure.attach(
        driver.get_screenshot_as_png(),
        name="screenshot_on_teardown",
        attachment_type=allure.attachment_type.PNG
    )
    driver.quit()


@pytest.fixture(scope="function")
def main_page(driver):
    """Fixture that opens the main page and returns MainPage object"""
    with allure.step(f"Open base URL: {BASE_URL}"):
        driver.get(BASE_URL)
    return MainPage(driver)


@pytest.fixture(scope="function")
def main_page_with_addresses(main_page):
    """Fixture that opens main page and enters predefined addresses"""
    with allure.step(f"Enter predefined addresses: From '{ADDRESS_FROM}', To '{ADDRESS_TO}'"):
        main_page.enter_addresses(ADDRESS_FROM, ADDRESS_TO)
    return main_page


@pytest.fixture(scope="function")
def main_page_with_same_address(main_page):
    """Fixture that opens main page and enters the same address in both fields"""
    with allure.step(f"Enter same address in both fields: '{ADDRESS_FROM}'"):
        main_page.enter_addresses(ADDRESS_FROM, ADDRESS_FROM)
    return main_page


@pytest.fixture(scope="function")
def main_page_fast_route(main_page_with_addresses):
    """Fixture that opens main page, enters addresses, and selects 'Быстрый' route"""
    with allure.step("Select 'Быстрый' route type"):
        main_page_with_addresses.select_fast_route()
    return main_page_with_addresses


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture screenshot on test failure"""
    outcome = yield
    rep = outcome.get_result()

    if rep.when == "call" and rep.failed:
        driver = None
        for fixture_name in item.fixturenames:
            if fixture_name == "driver":
                driver = item.funcargs.get("driver")
                break

        if driver:
            try:
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name="screenshot_on_failure",
                    attachment_type=allure.attachment_type.PNG
                )
            except Exception:
                pass
