# conftest.py
import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright


def pytest_addoption(parser):
    parser.addoption("--headless", action="store", default="false")
    parser.addoption("--auth", action="store", default=None)


@pytest.fixture(scope="session")
def browser_context_args(pytestconfig):
    return {
        "viewport": {"width": 1920, "height": 1080},
        "ignore_https_errors": True,
    }


@pytest.fixture(scope="session")
def browser(pytestconfig):
    headless = pytestconfig.getoption("headless") == "true"

    with sync_playwright() as p:
        browser = p.chromium.launch(
            channel="chrome",   # Force real Chrome
            headless=headless
        )
        yield browser
        browser.close()


#pytest --auth=auth/auth.json
@pytest.fixture(scope="function")
def context(browser, pytestconfig):
    auth_file = pytestconfig.getoption("auth")
    print(auth_file)

    if auth_file and os.path.exists(auth_file):
        context = browser.new_context(storage_state=auth_file)
    else:
        context = browser.new_context()

    yield context
    context.close()


@pytest.fixture(scope="function")
def page(context):
    page = context.new_page()
    yield page
    page.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        page = item.funcargs.get("page", None)

        if page:
            if not os.path.exists("screenshots"):
                os.makedirs("screenshots")

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name
            path = f"screenshots/{test_name}_{timestamp}.png"

            page.screenshot(path=path)
            print(f"\n📸 Screenshot saved: {path}")