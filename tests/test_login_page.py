import pytest
from utils.driver_factory import get_driver
from pages.home_page import HomePage
from pages.login_page import LoginPage
import config.config as config

@pytest.fixture
def setup():
    driver = get_driver("chrome")
    driver.get(config.BASE_URL)
    yield driver
    driver.quit()

def test_login_valid_credentials(setup):
    home = HomePage(setup)
    home.click_login()
    login = LoginPage(setup)
    login.login(config.VALID_EMAIL, config.VALID_PASSWORD)
    assert "courses" in setup.current_url, f"Unexpected post-login URL: {setup.current_url}"


def test_login_invalid_credentials(setup):
    home = HomePage(setup)
    home.click_login()
    login = LoginPage(setup)
    result = login.login(config.INVALID_EMAIL, config.INVALID_PASSWORD)
    assert result.lower() == "incorrect email or password", f"Expected error message, got: {result}"

def test_logout_functionality(setup):
    login_page = LoginPage(setup)
    login_page.login(config.VALID_EMAIL, config.VALID_PASSWORD)
    login_page.logout()
    assert config.BASE_URL in setup.current_url