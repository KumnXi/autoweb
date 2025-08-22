from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()
wd.implicitly_wait(10)

# 先寻找id是china的元素
china = wd.find_element(By.ID, 'china')

# 再选择该元素内部的p元素
elements = china.find_elements(By.XPATH, './/p')#要在某个元素内部使用xpath选择元素， 需要 在xpath表达式最前面加个点

# 打印结果
for element in elements:
    print('----------------')
    print(element.get_attribute('outerHTML'))