from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print(driver.title)
time.sleep(2)

driver.get("https://www.youtube.com")
print(driver.current_url)
time.sleep(2)

driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)

driver.refresh()
time.sleep(2)

driver.maximize_window()
time.sleep(1)
driver.minimize_window()
time.sleep(2)
driver.maximize_window()

driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(2)

driver.find_element(By.ID, "fname").clear()
driver.find_element(By.ID, "fname").send_keys("Lakshmi")
time.sleep(1)

driver.find_element(By.NAME, "lname").clear()
driver.find_element(By.NAME, "lname").send_keys("Sowjanya")
time.sleep(1)


driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
time.sleep(2)
driver.back()

driver.get("https://www.w3schools.com/html/tryit.asp?filename=tryhtml_radio")
driver.switch_to.frame("iframeResult")
driver.find_element(By.XPATH, "//input[@value='male']").click()
time.sleep(1)
driver.find_element(By.XPATH, "//input[@value='female']").click()
time.sleep(1)
driver.switch_to.default_content()


driver.find_element(By.CSS_SELECTOR, "input[value='female']").click()
time.sleep(1)

driver.find_element(By.XPATH, "//input[@value='Bike']").click()
time.sleep(1)

driver.find_element(By.NAME, "vehicle2").click()
time.sleep(1)

driver.find_element(By.CLASS_NAME, "w3-btn").click()
time.sleep(2)
driver.back()

driver.get("https://www.w3schools.com/")
driver.find_element(By.ID, "search2").send_keys("Python")
time.sleep(1)

driver.find_element(By.ID, "learntocode_searchicon").click()
time.sleep(2)

heading = driver.find_element(By.TAG_NAME, "h1").text
print(heading)
time.sleep(1)

element = driver.find_element(By.TAG_NAME, "h2").text
print(element)
time.sleep(1)

driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_select")
driver.switch_to.frame("iframeResult")
dropdown = Select(driver.find_element(By.ID, "cars"))
dropdown.select_by_visible_text("Saab")
time.sleep(2)

for option in dropdown.options:
    print(option.text)
time.sleep(2)
driver.switch_to.default_content()

driver.get("https://www.w3schools.com/")
driver.find_element(By.LINK_TEXT, "Learn HTML").click()
time.sleep(2)

driver.find_element(By.PARTIAL_LINK_TEXT, "HTML").click()
time.sleep(2)

driver.save_screenshot("screenshot.png")
time.sleep(1)

driver.close()
driver.quit()
