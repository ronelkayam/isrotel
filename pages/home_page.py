import logging
import time

from utils.config import BASE_URL,HOTEL

class HomePage:
    def __init__(self, page):
        self.page = page
        self.url = BASE_URL

    def goto(self):
        self.page.goto(self.url)

    def accept_cookies_if_present(self):
        try:
            self.page.locator("button:has-text('אישור הכל')").click(timeout=3000)
        except:
            logging.error("cookies aren't accepting")


    def get_hotel_element(self):
        return self.page.get_by_placeholder("הקלידו מלון או אזור")

    def fill_hotel(self,hotel = HOTEL):
        hotel_element = self.get_hotel_element()
        hotel_element.clear()
        hotel_element.fill(hotel)

    def get_date_element(self):
        return self.page.locator("#drp_autogen0")

    def click_date_element(self):
        self.get_date_element().click()
        time.sleep(15)

    def validate_date_is_clickable(self):
        self.get_date_element().evaluate(
        "el => el.classList.contains('comiseo-daterangepicker-active')"
    )


    def fill_from_date(self):
        self.page.locator('td[data-year="2025"][data-month="9"]').locator('a', has_text="15").click()

    def fill_end_date(self):
        self.page.locator('td[data-year="2025"][data-month="9"]').locator('a', has_text="22").click()

    def get_continue_dates_element(self):
        return self.page.locator(".ui-priority-primary.ui-button.ui-corner-all.ui-widget")

    def click_continue_dates(self):
        self.get_continue_dates_element().click()

    def get_rooms_and_people_number_element(self):
        return self.page.locator(".am-fb-rooms is-clicked is-active")

    def get_search_button(self):
        return self.page.locator("button.am-fb-submit.js-am-fb-submit")

    def click_search_button(self):
        self.page.wait_for_timeout(3000)
        self.get_search_button().click()
