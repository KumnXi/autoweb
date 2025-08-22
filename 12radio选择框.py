from selenium import webdriver 
from selenium.webdriver.common.by import By

wd = webdriver.Edge()   

wd.implicitly_wait(10)  

wd.get('https://www.byhy.net/cdn2/files/selenium/test2.html')

eles = wd.find_element(By.CSS_SELECTOR,'input[name=teacher][checked]')

print(eles.get_attribute('value'))#获取选中单选框的value属性值

wd.find_element(By.CSS_SELECTOR,'#s_radio input[value=小雷老师]').click()#点击单选框

ele = wd.find_element(By.CSS_SELECTOR,'input[name=teacher]:checked')#：checked伪类 选中状态的单选框

print(ele.get_attribute('value'))   #获取选中单选框的value属性值
input()
wd.quit()

