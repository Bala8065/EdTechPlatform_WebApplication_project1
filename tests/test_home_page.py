import pytest
from utils.driver_factory import get_driver
from pages.home_page import HomePage
import config.config as config

@pytest.fixture
def setup():
    driver = get_driver("chrome")
    driver.get(config.BASE_URL)
    yield driver
    driver.quit()

def test_url_is_valid(setup):
    assert config.BASE_URL in setup.current_url

def test_page_title(setup):
    home = HomePage(setup)
    assert home.get_title() == "GUVI | Learn to code in your native language"

def test_login_button_visible_clickable(setup):
    home = HomePage(setup)
    assert home.is_login_visible()
    home.click_login()
    assert "sign-in" in setup.current_url

def test_signup_button_visible_clickable(setup):
    home = HomePage(setup)
    assert home.is_signup_visible()
    home.click_signup()
    assert "register" in setup.current_url

def test_navigation_to_signup(setup):
    home = HomePage(setup)
    home.click_signup()
    assert setup.current_url == "https://www.guvi.in/register/"

def test_menu_items_visible(setup):
    home = HomePage(setup)
    assert home.menu_items_visible(), "One or more menu items are not visible"

def test_dobby_assistant_present(setup):
    home = HomePage(setup)
    assert home.is_dobby_present(), "Dobby Assistant did not appear within the allowed time"
