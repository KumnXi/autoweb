from selenium import webdriver
from selenium.webdriver.common.by import By 

wd = webdriver.Edge()  # 指定 Edge 浏览器，会自动下载驱动

wd.implicitly_wait(10)  # 设置隐式等待时间为10秒

wd.get('https://www.byhy.net/cdn2/files/selenium/stock1.html')

element = wd.find_element(By.ID,'kw')

element.send_keys('通讯\n')  # 输入关键词并模拟回车

element.clear()

element.send_keys('科技\n')  # 输入新关键词并模拟回车

print(element.get_attribute('class'))#get_attribute方法获取元素的属性值
print(element.get_attribute('value')) # 获取输入框中的文本

input()

wd.quit()  # 关闭浏览器