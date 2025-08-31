from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage(BasePage):
    LOGIN_BTN = (By.ID, "login-btn")
    SIGNUP_BTN = (By.LINK_TEXT, "Sign up")
    COURSES_MENU = (By.XPATH,"//a[@class='⭐️rwl3jt-0 my-2 cursor-pointer ml-2 mr-6 text-base font-normal text-gray-500 text-nowrap']")
    LIVE_CLASSES_MENU = (By.XPATH,"//p[@id='liveclasseslink']")
    PRACTICE_MENU = (By.XPATH,"//p[@id='practiceslink']")
    DOBBY_IFRAME = (By.CSS_SELECTOR, "iframe[title*='Dobby']")
    DOBBY_WIDGET = (By.CSS_SELECTOR, "div.dobby-chat-container")  # adj

    def click_login(self):
        self.click(self.LOGIN_BTN)

    def click_signup(self):
        self.click(self.SIGNUP_BTN)

    def is_login_visible(self):
        return self.is_displayed(self.LOGIN_BTN)

    def is_signup_visible(self):
        return self.is_displayed(self.SIGNUP_BTN)

    def menu_items_visible(self):
        try:
            wait = WebDriverWait(self.driver, 15)  # wait for elements to appear
            courses = wait.until(EC.visibility_of_element_located(self.COURSES_MENU))
            live = wait.until(EC.visibility_of_element_located(self.LIVE_CLASSES_MENU))
            practice = wait.until(EC.visibility_of_element_located(self.PRACTICE_MENU))
            return courses.is_displayed() and live.is_displayed() and practice.is_displayed()
        except Exception as e:
            print("Menu visibility check failed:", e)
            return False

    def is_dobby_present(self, timeout=20):
        from selenium.common.exceptions import TimeoutException

        iframes = self.driver.find_elements(By.TAG_NAME, "iframe")
        for frame in iframes:
            try:
                self.driver.switch_to.frame(frame)
                widget = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, "div"))
                )
                if "dobby" in widget.get_attribute("class").lower() or "chat" in widget.get_attribute("class").lower():
                    return True
            except TimeoutException:
                pass
            finally:
                self.driver.switch_to.default_content()

        return False
