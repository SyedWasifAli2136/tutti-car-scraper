from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# Google credentials
import os
from dotenv import load_dotenv
load_dotenv()
GOOGLE_EMAIL = os.getenv("GOOGLE_EMAIL", "")
GOOGLE_PASSWORD = os.getenv("GOOGLE_PASSWORD", "")

# Tutti.ch credentials
TUTTI_EMAIL = os.getenv("TUTTI_EMAIL", "")
TUTTI_PASSWORD = os.getenv("TUTTI_PASSWORD", "")

# Setup Chrome options
options = webdriver.ChromeOptions()
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)

# Launch Chrome
driver = webdriver.Chrome(options=options)
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

try:
    # Go to Google sign-in
    driver.get("https://accounts.google.com/signin")
    
    # Enter Google email
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[type="email"]'))
    )
    email_input.send_keys(GOOGLE_EMAIL)
    driver.find_element(By.ID, "identifierNext").click()
    
    # Enter Google password
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="Passwd"]'))
    )
    password_input.send_keys(GOOGLE_PASSWORD)
    driver.find_element(By.ID, "passwordNext").click()
    
    # Wait for Google login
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
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Keine Einwilligung')]"))
    )
    keine_button.click()
    time.sleep(3)
    
    # Click on "Mein tutti.ch" dropdown
    mein_tutti = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Mein tutti.ch')]"))
    )
    mein_tutti.click()
    print("Clicked 'Mein tutti.ch' dropdown")
    time.sleep(2)
    
    # Wait for user to manually click Einloggen
    print("\n" + "="*50)
    print("Please manually click the 'Einloggen' button in the dropdown")
    print("Waiting 15 seconds for you to click...")
    print("="*50)
    time.sleep(15)
    
    # Wait for the login form to appear and be fully loaded
    print("Waiting for tutti.ch login form to load...")
    time.sleep(5)
    
    # Debug: Print all input fields on the page
    print("\n=== DEBUG: Looking for all input fields ===")
    all_inputs = driver.find_elements(By.TAG_NAME, "input")
    print(f"Found {len(all_inputs)} input fields in main page")
    for i, inp in enumerate(all_inputs):
        try:
            if inp.is_displayed():
                print(f"Input {i}: type='{inp.get_attribute('type')}', name='{inp.get_attribute('name')}', id='{inp.get_attribute('id')}', placeholder='{inp.get_attribute('placeholder')}'")
        except:
            pass
    
    # Debug: Check for iframes
    iframes = driver.find_elements(By.TAG_NAME, "iframe")
    print(f"\nFound {len(iframes)} iframes on the page")
    
    # Try to find the email input in main page first
    email_input = None
    password_input = None
    
    # Check if we need to switch to an iframe
    for i, iframe in enumerate(iframes):
        try:
            print(f"Trying iframe {i}...")
            driver.switch_to.frame(iframe)
            
            # Check inputs in iframe
            iframe_inputs = driver.find_elements(By.TAG_NAME, "input")
            print(f"  Found {len(iframe_inputs)} inputs in iframe {i}")
            for j, inp in enumerate(iframe_inputs):
                try:
                    if inp.is_displayed():
                        print(f"  Input {j}: type='{inp.get_attribute('type')}', name='{inp.get_attribute('name')}'")
                except:
                    pass
            
            email_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='email']")
            if len(email_inputs) > 0:
                print(f"Found email input in iframe {i}!")
                email_input = email_inputs[0]
                break
            driver.switch_to.default_content()
        except Exception as e:
            print(f"  Error in iframe {i}: {e}")
            driver.switch_to.default_content()
    
    # If not found in iframe, look in main page
    if email_input is None:
        print("Looking for email input in main page...")
        try:
            email_input = WebDriverWait(driver, 5).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
            )
        except:
            print("Could not find input[type='email'], trying other selectors...")
            # Try finding any visible input that might be the email field
            visible_inputs = [inp for inp in all_inputs if inp.is_displayed()]
            if len(visible_inputs) >= 2:
                print(f"Found {len(visible_inputs)} visible inputs, using first two as email and password")
                email_input = visible_inputs[0]
                password_input = visible_inputs[1]
            else:
                raise Exception("Could not find email and password fields")
    
    # Scroll to the email field to ensure it's visible
    driver.execute_script("arguments[0].scrollIntoView(true);", email_input)
    time.sleep(1)
    
    # Clear and enter email with JavaScript to ensure it works
    driver.execute_script("arguments[0].value = '';", email_input)
    time.sleep(0.5)
    
    # Click on the field first
    email_input.click()
    time.sleep(0.5)
    
    # Type email slowly
    for char in TUTTI_EMAIL:
        email_input.send_keys(char)
        time.sleep(0.05)
    
    print(f"Entered email: {TUTTI_EMAIL}")
    time.sleep(1)
    
    # Find password field if not already found
    if password_input is None:
        password_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    
    # Scroll to password field
    driver.execute_script("arguments[0].scrollIntoView(true);", password_input)
    time.sleep(1)
    
    # Clear and enter password
    driver.execute_script("arguments[0].value = '';", password_input)
    time.sleep(0.5)
    
    # Click on the field first
    password_input.click()
    time.sleep(0.5)
    
    # Type password slowly
    for char in TUTTI_PASSWORD:
        password_input.send_keys(char)
        time.sleep(0.05)
    
    print("Entered password")
    time.sleep(2)
    
    # Take a screenshot for debugging
    driver.save_screenshot("before_login_click.png")
    print("Screenshot saved as 'before_login_click.png'")
    
    # Click Einloggen button on login form
    login_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Einloggen')]"))
    )
    driver.execute_script("arguments[0].click();", login_button)
    print("Clicked final Einloggen button")
    
    # Wait for tutti.ch login to complete
    time.sleep(5)
    
    print("\nSuccessfully logged into tutti.ch!")
    input("Press Enter to close...")
    
except Exception as e:
    print(f"\nError occurred: {e}")
    import traceback
    traceback.print_exc()
    driver.save_screenshot("error_screenshot.png")
    print("Error screenshot saved as 'error_screenshot.png'")
    input("Press Enter to close...")
    
finally:
    driver.quit()