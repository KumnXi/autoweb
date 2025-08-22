from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()

wd.implicitly_wait(10)

wd.get("http://127.0.0.1/mgr/sign.html")

element = wd.find_element(By.CSS_SELECTOR, '#username')

element.send_keys("byhy")

element = wd.find_element(By.CSS_SELECTOR, '#password')

element.send_keys("88888888")

elemrnt = wd.find_element(By.CSS_SELECTOR, '.btn.btn-primary.btn-block.btn-flat')

elemrnt.click()

element = wd.find_elements(By.CSS_SELECTOR,'.search-result-item')

for ele in element:
    print(ele.text)

input()

wd.quit()