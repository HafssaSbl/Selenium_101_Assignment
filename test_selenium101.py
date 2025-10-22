from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

USERNAME = "HAFSSA SABIL"
ACCESS_KEY = "LTC_9052691"

capabilities_chrome = {
    "browserName": "Chrome",
    "browserVersion": "latest",
    "platformName": "Windows 10",
    "LT:Options": {
        "username": USERNAME,
        "accessKey": ACCESS_KEY,
        "build": "Selenium101Assignment",
        "name": "TestScenario",
        "network": True,
        "video": True,
        "console": True,
        "visual": True
    }
}


remote_url = f"https://{USERNAME}:{ACCESS_KEY}@hub.lambdatest.com/wd/hub"


driver = webdriver.Remote(command_executor=remote_url, desired_capabilities=capabilities_chrome)
driver.maximize_window()
wait = WebDriverWait(driver, 10)


driver.get("https://www.lambdatest.com/selenium-playground")
driver.find_element(By.LINK_TEXT, "Simple Form Demo").click()


assert "simple-form-demo" in driver.current_url


message = "Welcome to LambdaTest"
input_box = driver.find_element(By.ID, "user-message")
input_box.clear()
input_box.send_keys(message)

driver.find_element(By.CSS_SELECTOR, "button[onclick='showInput();']").click()

output_message = driver.find_element(By.ID, "message").text
assert output_message == message

driver.get("https://www.lambdatest.com/selenium-playground")
driver.find_element(By.LINK_TEXT, "Drag & Drop Sliders").click()

slider = driver.find_element(By.XPATH, "//input[@value='15']")
target_value = 95

actions = ActionChains(driver)
while int(driver.find_element(By.ID, "range").get_attribute("value")) < target_value:
    actions.click_and_hold(slider).move_by_offset(5, 0).release().perform()
time.sleep(1)


slider_value = driver.find_element(By.ID, "range").get_attribute("value")
assert int(slider_value) == target_value


driver.get("https://www.lambdatest.com/selenium-playground")
driver.find_element(By.LINK_TEXT, "Input Form Submit").click()

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

name_field = driver.find_element(By.NAME, "name")
assert name_field.get_attribute("required") == "true"


driver.find_element(By.NAME, "name").send_keys("Hafssa")
driver.find_element(By.NAME, "email").send_keys("hafssa@example.com")
driver.find_element(By.NAME, "password").send_keys("Password123")
driver.find_element(By.NAME, "company").send_keys("Test Company")
driver.find_element(By.NAME, "website").send_keys("https://example.com")
driver.find_element(By.NAME, "city").send_keys("Casablanca")


select_country = Select(driver.find_element(By.NAME, "country"))
select_country.select_by_visible_text("United States")

driver.find_element(By.NAME, "address").send_keys("123 Test Street")
driver.find_element(By.NAME, "state").send_keys("CA")
driver.find_element(By.NAME, "zip").send_keys("12345")

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

success_msg = wait.until(
    EC.visibility_of_element_located((By.XPATH, "//p[contains(text(), 'Thanks for contacting us')]"))
).text
assert "Thanks for contacting us" in success_msg


driver.quit()
print("Tous les scénarios ont été exécutés avec succès !")
