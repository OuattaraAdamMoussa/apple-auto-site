from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def get_chrome_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")  # Décommenter pour une remote execution (Pour être précis avec des outils comme selenuim grid
    #Ceci est utilisé lorsqu'on veut faire des tests sur un serveur distant comme les tests en parallèle et autre
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    return driver