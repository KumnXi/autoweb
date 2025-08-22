from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()
wd.implicitly_wait(10)

wd.get("https://www.byhy.net/cdn2/files/selenium/test1.html")

wd.find_element(By.XPATH, "//p[2]")#选择p类型的第二个元素
wd.find_element(By.XPATH, "//div/*[2]")#选择div下的第二个元素
wd.find_element(By.XPATH, "//option[position()<=2]")#调用position函数选择option下的前两个元素
wd.find_element(By.XPATH,"//*[@class='single_choice'] | //*[@class='multi_choice']")#|表示两者同时选中
#Xpath还可以向上寻找父节点，使用..表示父节点
wd.find_element(By.XPATH,"//span[text()='选项1']/..")#找到span的父节点
#Xpath也可以选择兄弟节点
wd.find_element(By.XPATH,"//span[text()='选项1']/../following-sibling::div")#找到span的下一个兄弟节点