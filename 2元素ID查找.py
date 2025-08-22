from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()
#创建WebDriver对象
wd.get('https://www.byhy.net/cdn2/files/selenium/stock1.html')
#调用WebDriver的get方法，打开浏览器指定网址
element = wd.find_element(By.ID,'kw')
#使用find_element方法查找元素，By.ID指定通过ID查找
element.send_keys('股份')#可以添加\n来模拟回车键
#使用send_keys方法向输入框发送文本
element = wd.find_element(By.ID,'go')
#再次使用find_element方法查找另一个元素
element.click()
#点击元素，模拟用户操作
input('按回车退出')
#等待用户输入，按回车键后继续
wd.quit()
# 退出浏览器