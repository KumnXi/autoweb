from selenium import webdriver 
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select    

wd = webdriver.Edge()   

wd.implicitly_wait(10)  

wd.get('https://www.byhy.net/cdn2/files/selenium/test2.html')

eles = wd.find_element(By.CSS_SELECTOR,'#ss_single option[selected]')

print(eles.get_attribute('value'))#获取选中单选框的value属性值
input()
wd.quit()
