from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv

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

car_urls = set()  # Store unique URLs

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
    time.sleep(25)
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
    time.sleep(5)

    # Extract car links from multiple pages
    for page in range(1, 101):  # Change 6 to however many pages you want
        if page > 1:
            url = f"https://www.tutti.ch/de/q/autos/Ak8CkY2Fyc5TAwMDA?sorting=newest&page={page}"
            driver.get(url)
            time.sleep(10)

        # Find all car links on current page
        links = driver.find_elements(By.CSS_SELECTOR, "a[href*='/vi/']")
        for link in links:
            href = link.get_attribute("href")
            if href and "/fahrzeuge/autos/" in href:
                car_urls.add(href)

        print(f"Page {page}: Found {len(car_urls)} total unique car URLs")

    # Save to CSV
    with open("car_urls.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["car_url"])
        for url in car_urls:
            writer.writerow([url])

    print(f"Saved {len(car_urls)} car URLs to car_urls.csv")
    input("Press Enter to close...")

finally:
    driver.quit()
