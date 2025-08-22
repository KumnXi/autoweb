from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Edge()
driver.implicitly_wait(10)
driver.get("https://www.byhy.net/cdn2/files/selenium/test1.html")

elements = driver.find_elements(By.XPATH,"/html/body/div/select")#绝对路径选择
elements = driver.find_elements(By.XPATH, "//div//p")#相对路径选择
elements1 = driver.find_elements(By.XPATH, "//div/*")#通配符即选择对应任意节点名的元素
for element in elements1:
    print(element.get_attribute('outerHTML'))

for ele in elements:
    print(ele.text)

input()
driver.quit()