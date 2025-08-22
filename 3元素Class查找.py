from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()
# 创建 WebDriver 对象
wd.get('https://www.byhy.net/cdn2/files/selenium/sample1.html')
# 调用 WebDriver 的 get 方法，打开浏览器指定网址
elements = wd.find_elements(By.CLASS_NAME,'animal')
# 使用 find_elements 方法查找元素，By.CLASS_NAME 指定通过类名查找
for element in elements:
    print(element.text) 
# 遍历找到的元素，打印每个元素的文本内容
input('按回车退出') 
wd.quit()
# 退出浏览器