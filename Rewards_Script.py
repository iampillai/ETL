from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time, random, sys

PROFILE_PATH = r"C:\SeleniumProfile"
ai_topics = ["artificial intelligence", "machine learning", "deep learning", 
             "natural language processing", "computer vision", "reinforcement learning",
             "AI ethics", "AI in healthcare", "AI in education", "AI in finance",
             "AI in robotics", "chatbots", "large language models", "transformer architecture",
             "self-driving cars", "AI image generation", "GANs", "Kerala"]

options = webdriver.ChromeOptions()
options.add_argument(f"--user-data-dir={PROFILE_PATH}")
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option('useAutomationExtension', False)
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--no-sandbox")
# Add user agent to look more real
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")

driver = webdriver.Chrome(options=options)
driver.set_page_load_timeout(30)

# Hide webdriver property
driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

def is_captcha_or_challenge_present(driver):
    """Return a short descriptive string if a known challenge page is present, otherwise None."""
    try:
        if driver.find_elements(By.XPATH, "//*[contains(text(), 'Please solve the challenge')]"):
            return "Please solve the challenge text detected"
        if driver.find_elements(By.XPATH, "//*[contains(text(), 'verify you are human')]"):
            return "Human verification text detected"
        if driver.find_elements(By.CSS_SELECTOR, "iframe[src*='captcha']"):
            return "CAPTCHA iframe detected"
        if driver.find_elements(By.LINK_TEXT, "Sign in") and "bing.com" in driver.current_url:
            return "Sign in prompt detected"
    except Exception:
        pass
    return None

def human_like_mouse_move(driver):
    """Simulate random mouse movements"""
    action = ActionChains(driver)
    for _ in range(3):
        x_offset = random.randint(50, 300)
        y_offset = random.randint(50, 300)
        action.move_by_offset(x_offset, y_offset).perform()
        time.sleep(random.uniform(0.1, 0.3))

try:
    for idx, topic in enumerate(ai_topics, start=1):
        driver.get("https://www.bing.com")
        time.sleep(random.uniform(3.0, 5.0))  # Increased wait time
        
        # Random mouse movements
        human_like_mouse_move(driver)

        # Check for challenge
        problem = is_captcha_or_challenge_present(driver)
        if problem:
            print(f"Aborting run: {problem} (at start of iteration {idx})")
            print("Please manually solve the CAPTCHA if present, then press Enter to continue...")
            input()  # Wait for user to solve CAPTCHA
            continue  # Try next search

        try:
            # Wait a bit before interacting
            time.sleep(random.uniform(1.0, 2.0))
            
            box = driver.find_element(By.NAME, "q")
            box.clear()
            
            # More human-like typing
            for ch in topic:
                box.send_keys(ch)
                time.sleep(random.uniform(0.05, 0.15))
            
            # Random pause before pressing Enter
            time.sleep(random.uniform(0.5, 1.5))
            box.send_keys(Keys.RETURN)
            
            print(f"[{idx}] Searching: {topic}")
            
            # Longer wait between searches
            wait_time = random.uniform(15, 25)  # Increased from 11
            print(f"Waiting {wait_time:.1f} seconds...")
            time.sleep(wait_time)

            # Check again after search
            problem = is_captcha_or_challenge_present(driver)
            if problem:
                print(f"Aborting run: {problem} (after searching '{topic}')")
                print("Please manually solve the CAPTCHA, then press Enter...")
                input()
                continue

        except Exception as e:
            print("Search error:", e)
            time.sleep(5)
            continue  # Try next search instead of breaking
            
finally:
    driver.quit()