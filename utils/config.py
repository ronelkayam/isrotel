from dotenv import load_dotenv
import os
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


load_dotenv()

BASE_URL = os.getenv("BASE_URL")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
HOTEL = os.getenv("HOTEL")
SEARCH_RESULT_URL = os.getenv("SEARCH_RESULT_URL")