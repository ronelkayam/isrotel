import pytest
from utils.playwright_setup import BrowserManager
from pages.home_page import HomePage
from pages.result_page import result_page


@pytest.fixture(scope="session")
def browser():
    bm = BrowserManager()
    yield bm
    bm.close()

def test_search_hotels(browser):
    page = browser.page
    home = HomePage(page)
    home.goto()
    home.accept_cookies_if_present()
    home.fill_hotel()
    home.click_date_element()
    home.validate_date_is_clickable()
    home.fill_from_date()
    home.fill_end_date()
    home.click_continue_dates()
    home.click_search_button()
    results = result_page(page)
    assert results.validate_result(), "ERROR! result page not loaded!!"