from selenium import webdriver

wd = webdriver.Edge() # 指定 Edge 浏览器，会自动下载驱动

wd.get('https://www.byhy.net/cdn2/files/selenium/stock1.html')

input('按回车退出') 

wd.quit() # 退出浏览器
# 注意：确保已安装 Edge 浏览器和相应的 WebDriver 