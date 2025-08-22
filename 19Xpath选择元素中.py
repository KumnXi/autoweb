from selenium import webdriver
from selenium.webdriver.common.by import By 

driver = webdriver.Edge()
driver.implicitly_wait(10)
driver.get("https://www.byhy.net/cdn2/files/selenium/test1.html")

elements = driver.find_elements(By.XPATH,"//*[@class = 'single_choice']")#根据属性class选择
#根据属性来选择元素格式是//*[@属性名='属性值']，xpath中一个元素有多个属性的时候要全部写完
# 要选择 style属性值 包含 color 字符串的 页面元素 ，可以这样 //*[contains(@style,'color')]
# 要选择 style属性值 以 color 字符串 开头 的 页面元素 ，可以这样 //*[starts-with(@style,'color')]
# 要选择 style属性值 以 某个 字符串 结尾 的 页面元素 ，大家可以推测是 //*[ends-with(@style,'color')]， 但是，很遗憾，这是xpath 2.0 的语法 ，目前浏览器都不支持