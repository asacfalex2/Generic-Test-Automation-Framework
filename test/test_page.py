# tests/test_page.py
import time

import pytest
from pages.GenericPage import SpecificPage

# Sample code on what test functions can be created
@pytest.mark.smoke
def test_login_success(page):
    specific_page = SpecificPage(page)

    specific_page.navigate("https://practicetestautomation.com/practice-test-login/")
    specific_page.login("student", "Password123")
    specific_page.verify_login_success()

def test_user_field_exist(page):
    specific_page = SpecificPage(page)

    specific_page.navigate("https://practicetestautomation.com/practice-test-login/")
    specific_page.verify_user_field_exist()

def test_pw_field_exists(page):
    specific_page = SpecificPage(page)

    specific_page.navigate("https://practicetestautomation.com/practice-test-login/")
    specific_page.verify_pw_field_exist()