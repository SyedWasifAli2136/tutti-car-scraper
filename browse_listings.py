from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

import os
from dotenv import load_dotenv
load_dotenv()
EMAIL = os.getenv("GOOGLE_EMAIL", "")
PASSWORD = os.getenv("GOOGLE_PASSWORD", "")

# Setup Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# Launch Chrome
driver = webdriver.Chrome(options=options)
driver.execute_script(
    "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
)

try:
    # Go to Google sign-in
    driver.get("https://accounts.google.com/signin")

    # Enter email
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="email"]'))
    )
    email_input.send_keys(EMAIL)
    driver.find_element(By.ID, "identifierNext").click()

    # Enter password
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="Passwd"]'))
    )
    password_input.send_keys(PASSWORD)
    driver.find_element(By.ID, "passwordNext").click()

    # Wait for login
    time.sleep(5)

    # Go to Google and search
    driver.get("https://www.google.com")

    # Search for tutti.ch
    search_box = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'textarea[name="q"]'))
    )
    search_box.send_keys("tutti.ch")
    search_box.submit()

    # Click first result
    time.sleep(3)
    first_result = driver.find_element(By.CSS_SELECTOR, "h3")
    first_result.click()

    # Wait 20 seconds then click "Keine Einwilligung" button
    time.sleep(30)
    keine_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Keine Einwilligung')]")
        )
    )
    keine_button.click()

    # Go directly to Autos page
    time.sleep(3)
    driver.get(
        "https://www.tutti.ch/de/q/autos/Ak8CkY2Fyc5TAwMDA?sorting=newest&page=1"
    )

    # Wait for page to load and scroll to trigger any lazy loading
    time.sleep(5)
    driver.execute_script("window.scrollTo(0, 500);")
    time.sleep(3)

    # Try multiple selectors for the first car
    selectors_to_try = [
        "a[href*='/listing/']",
        ".listing a",
        "[data-testid*='listing'] a",
        "div[class*='listing'] a",
        "h3 a",
        ".card a",
        "article:first-child a",
        ".listing-item:first-child a",
    ]

    first_car_clicked = False
    for selector in selectors_to_try:
        try:
            first_car = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, selector))
            )
            first_car.click()
            first_car_clicked = True
            print(f"Clicked first car using selector: {selector}")
            break
        except:
            continue

    if not first_car_clicked:
        print("Could not find first car link with any selector")
        # Try JavaScript as fallback
        driver.execute_script("""
            var firstLink = document.querySelector('a[href*="listing"], .listing a, article a, h3 a');
            if(firstLink) {
                firstLink.click();
                console.log('Clicked via JavaScript');
            }
        """)

    input("Press Enter to close...")

finally:
    driver.quit()
