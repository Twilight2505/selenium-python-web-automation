from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


def test_valid_login():
   driver = webdriver.Chrome()
   driver.get("https://rahulshettyacademy.com/client/#/auth/login")
   driver.maximize_window()
   driver.implicitly_wait(5)
   driver.find_element(By.ID,"userEmail").send_keys("sharvaritest@gmail.com")
   driver.find_element(By.ID,"userPassword").send_keys("Learning@123")
   driver.find_element(By.ID,"login").click()




