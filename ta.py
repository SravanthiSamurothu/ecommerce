from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time
# Setup driver
service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)
driver.maximize_window()
driver.get("https://www.facebook.com/r.php")
time.sleep(2)
def smoke_test():
    print("Starting Smoke Test...")
    driver.find_element(By.NAME, "firstname").send_keys("John")
    driver.find_element(By.NAME, "lastname").send_keys("Doe")
    driver.find_element(By.NAME, "reg_email__").send_keys("johndoe123@gmail.com")
    driver.find_element(By.NAME, "reg_passwd__").send_keys("Test@123")
    Select(driver.find_element(By.NAME, "birthday_day")).select_by_visible_text("10")
    Select(driver.find_element(By.NAME, "birthday_month")).select_by_visible_text("Jan")
    Select(driver.find_element(By.NAME, "birthday_year")).select_by_visible_text("2000")
    driver.find_element(By.XPATH, "//input[@value='2']").click()
    driver.find_element(By.NAME, "websubmit").click()
    time.sleep(5)
    print("Smoke Test Completed.\n")
def alpha_test():
    print("Starting Alpha Test...")
    driver.get("https://www.facebook.com/r.php")
    time.sleep(2)
    driver.find_element(By.NAME, "firstname").send_keys(" ")
    driver.find_element(By.NAME, "lastname").send_keys("Doe")
    driver.find_element(By.NAME, "reg_email__").send_keys("invalidemail")
    driver.find_element(By.NAME, "reg_passwd__").send_keys("123")
    Select(driver.find_element(By.NAME, "birthday_day")).select_by_visible_text("1")
    Select(driver.find_element(By.NAME, "birthday_month")).select_by_visible_text("Jan")
    Select(driver.find_element(By.NAME, "birthday_year")).select_by_visible_text("2015")
    driver.find_element(By.NAME, "websubmit").click()
    time.sleep(2)
    errors = driver.find_elements(By.XPATH, "//div[contains(text(),'Please')]")
    for error in errors:
        print("Alpha Test Error:", error.text)
    print("Alpha Test Completed.\n")
def beta_test():
    print("Starting Beta Test...")
    test_data = [
        {"firstname": "Alice", "lastname": "Smith", "email": "alice123@gmail.com", "password": "Alice@1234", "gender": "1"},
        {"firstname": "Bob", "lastname": "Brown", "email": "bob123@gmail.com", "password": "Bob@1234", "gender": "2"}
    ]
    for data in test_data:
        driver.get("https://www.facebook.com/r.php")
        time.sleep(2)
        driver.find_element(By.NAME, "firstname").send_keys(data["firstname"])
        driver.find_element(By.NAME, "lastname").send_keys(data["lastname"])
        driver.find_element(By.NAME, "reg_email__").send_keys(data["email"])
        driver.find_element(By.NAME, "reg_passwd__").send_keys(data["password"])
        Select(driver.find_element(By.NAME, "birthday_day")).select_by_visible_text("10")
        Select(driver.find_element(By.NAME, "birthday_month")).select_by_visible_text("Jan")
        Select(driver.find_element(By.NAME, "birthday_year")).select_by_visible_text("2000")
        driver.find_element(By.XPATH, f"//input[@value='{data['gender']}']").click()
        driver.find_element(By.NAME, "websubmit").click()
        print(f"Beta Test: Form submitted for {data['firstname']} {data['lastname']}")
        time.sleep(3)
    print("Beta Test Completed.\n")
# Run tests
smoke_test()
alpha_test()
beta_test()
driver.quit()
