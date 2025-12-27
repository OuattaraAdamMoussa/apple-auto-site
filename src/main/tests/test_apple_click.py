import time
import pytest
from src.main.utils.driver_factory import get_chrome_driver
from src.main.pages.apple_home_page import AppleHomePage

class TestAppleEnSavoirPlus:

    @pytest.fixture
    def driver(self):
        driver = get_chrome_driver()
        yield driver
        driver.quit()

    def test_click_en_savoir_plus_and_wait(self, driver):
        home_page = AppleHomePage(driver)
        home_page.open()

        # Cliquer sur "En savoir plus"
        home_page.click_en_savoir_plus()

        # Attendre 10 secondes
        print("Attente de 10 secondes...")
        time.sleep(10)

        # Optionnel : vérifier que la page a changé
        print("URL actuelle :", driver.current_url)