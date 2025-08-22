from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()

wd.get('https://www.byhy.net/cdn2/files/selenium/sample1.html')

# 根据属性选择元素
element = wd.find_element(By.CSS_SELECTOR, '[href="http://www.miitbeian.gov.cn"]')#css选择器直接使用属性选择

# 打印出元素对应的html
print(element.get_attribute('outerHTML'))

input()

wd.quit()   