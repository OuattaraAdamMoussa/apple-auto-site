from selenium.webdriver.common.by import By
from src.main.pages.base_page import BasePage

class AppleHomePage(BasePage):
    URL = "https://www.apple.com/com/"
    EN_SAVOIR_PLUS_BUTTON = (By.XPATH, "//a[contains(text(), 'En savoir plus')]")

    def open(self):
        self.driver.get(self.URL)

    def click_en_savoir_plus(self):
        self.click_element(self.EN_SAVOIR_PLUS_BUTTON)