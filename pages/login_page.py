from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class LoginPage(BasePage):
    EMAIL_INPUT = (By.ID, "email")  # replace with actual locator
    PASSWORD_INPUT = (By.ID, "password")  # replace with actual locator
    LOGIN_BUTTON = (By.ID, "login-btn")  # replace with actual locator
    ERROR_MSG = (By.XPATH, "//div[@class='invalid-feedback']")
    DASHBOARD_INDICATOR = ("css selector", "div.dashboard")  # your actual selector
    USER_MENU = (By.CSS_SELECTOR, "button[data-toggle='dropdown']")
    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a[href='/logout']")

    def login(self, email, password, timeout=10):
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

        wait = WebDriverWait(self.driver, timeout)
        try:
            # Wait for dashboard (valid login)
            wait.until(EC.presence_of_element_located(self.DASHBOARD_INDICATOR))
            return "success"
        except TimeoutException:
            # Wait for error message (invalid login)
            try:
                error_element = wait.until(EC.presence_of_element_located(self.ERROR_MSG))
                return error_element.text
            except TimeoutException:
                return ""  # No error found

    def get_error_message(self, timeout=5):
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.visibility_of_element_located(self.ERROR_MSG))
            return element.text
        except (TimeoutException, NoSuchElementException):
            return ""

    def logout(self, timeout=10):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.USER_MENU)
            ).click()
            WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.LOGOUT_BUTTON)
            ).click()
            WebDriverWait(self.driver, timeout).until(
                lambda d: "login" in d.current_url or d.current_url.endswith("/")
            )
        except TimeoutException:
            raise AssertionError("Logout button was not found or clickable")