from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from .config import HEADLESS

def create_driver():
    options = Options()
    if HEADLESS:
        options.add_argument('--headless=new')
    options.add_argument('--window-size=1440,1000')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    return webdriver.Chrome(options=options)
