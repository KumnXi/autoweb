from selenium import webdriver 
from selenium.webdriver.common.by import By

wd = webdriver.Edge()   

wd.implicitly_wait(10)  

wd.get('https://www.byhy.net/cdn2/files/selenium/test2.html')

eles = wd.find_elements(By.CSS_SELECTOR,'input[name=teachers1]:checked')

for ele in eles:
    ele.click()#点击单选框使所有先把已经选中的选项全部点击一下,确保都是未选状态

wd.find_element(By.CSS_SELECTOR,'#s_checkbox input[value=小雷老师]').click()#点击单选框



print(ele.get_attribute('value'))   #获取选中单选框的value属性值
input()
wd.quit()
