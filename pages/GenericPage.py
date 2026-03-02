from pages.BasePage import BasePage
from locators.locator_specific_page import SpecificPageLocators as Locators

class SpecificPage(BasePage):

    #Sample code on what functions can be created
    def login(self, username: str, password: str):
        self.fill(Locators.USERNAME_INPUT, username)
        self.fill(Locators.PASSWORD_INPUT, password)
        self.click(Locators.LOGIN_BUTTON)

    def verify_login_success(self):
        self.should_be_visible(Locators.DASHBOARD_LABEL)

    def verify_user_field_exist(self):
        self.should_be_visible(Locators.USERNAME_INPUT)

    def verify_pw_field_exist(self):
        self.should_be_visible(Locators.PASSWORD_INPUT)