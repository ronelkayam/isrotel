import logging

from utils.config import SEARCH_RESULT_URL

class result_page:

    def __init__(self, page):
        self.page = page
        self.url = SEARCH_RESULT_URL

    def validate_result(self):
        logging.info(f"Expected URL: {self.url}")
        logging.info(f"Actual URL: {self.page.url}")
        return self.page.url in self.url

