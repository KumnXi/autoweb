from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()  # 指定 Edge 浏览器，会自动下载驱动

wd.implicitly_wait(10)  # 设置隐式等待时间为10秒

wd.get('https://www.byhy.net/cdn2/files/selenium/stock1.html')

element = wd.find_element(By.ID,'kw')# 定位到输入框元素

element.send_keys('通讯\n')# 输入关键词并模拟回车

element = wd.find_element(By.ID,'1')

print(element.text)  # 输出搜索结果的文本内容

input('输入回车键结束')

wd.quit()  # 关闭浏览器

