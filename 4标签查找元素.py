from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()# 指定 Edge 浏览器，会自动下载驱动

wd.get('https://www.byhy.net/cdn2/files/selenium/stock1.html')
# 打开指定网址

element = wd.find_elements(By.TAG_NAME,'button')
# 使用 find_elements 方法查找所有按钮元素，By.TAG_NAME 指定通过标签名查找
# 标签名为 'button' 的元素
for btn in element:
    print(btn.text)
# 遍历找到的按钮元素，打印每个按钮的文本内容

input('按回车退出') # 等待用户输入，按回车键后继续

wd.quit() # 退出浏览器