import os
import time
from datetime import datetime

from playwright.sync_api import Page, expect

class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # Navigation
    def navigate(self, url: str):
        self.page.goto(url)

    # Click
    def click(self, locator: str):
        self.page.locator(locator).click()

    # Fill
    def fill(self, locator: str, text: str):
        self.page.locator(locator).fill(text)

    # Visibility
    def is_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()

    # Wait
    def wait_for(self, locator: str, timeout: int = 5000):
        self.page.locator(locator).wait_for(timeout=timeout)

    # Get Text
    def get_text(self, locator: str) -> str:
        return self.page.locator(locator).inner_text()

    # Assertion Wrapper
    def should_be_visible(self, locator: str):
        expect(self.page.locator(locator)).to_be_visible()

    def should_have_text(self, locator: str, text: str):
        expect(self.page.locator(locator)).to_have_text(text)

    #Screenshot
    def take_screenshot(self, name: str = "screenshot"):
        if not os.path.exists("screenshots"):
            os.makedirs("screenshots")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        path = f"screenshots/{name}_{timestamp}.png"
        self.page.screenshot(path=path)
        return path

    #Click but waits
    def smart_click(self, locator: str, timeout: int = 10000):
        element = self.page.locator(locator)

        element.wait_for(state="visible", timeout=timeout)
        expect(element).to_be_enabled()

        try:
            element.click(timeout=timeout)
        except Exception:
            # Retry once if intercepted
            time.sleep(1)
            element.click(timeout=timeout)