from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()

wd.implicitly_wait(10)

wd.get("https://www.byhy.net/cdn2/files/selenium/sample1a.html")

element = wd.find_element(By.CSS_SELECTOR, '#t1,#t2')#用,表示两个同时选择

elements = wd.find_element(By.CSS_SELECTOR, '#t1 span,#t1 p')#css中,的运算级要小于>的运算级

elementss = wd.find_element(By.CSS_SELECTOR, 'span:nth-child(2)')#使用nth-child可以指定选择的元素是父元素的第几个子节点

elementsss = wd.find_element(By.CSS_SELECTOR, 'p:nth-last-child(1)')#选择的是父元素的倒数第几个子节点使用nth-last-child

elementssss = wd.find_element(By.CSS_SELECTOR, 'span:nth-of-type(1)')#我们可以指定选择的元素是父元素的第几个某类型的子节点使用nth-of-type

##使用nth-of-type与nth-child的区别在于nth-of-type只会选择指定类型的元素
# 而nth-child会选择所有类型的元素

print(element.text)

print(elements.text)

print(elementss.text)

print(elementsss.text)

print(elementssss.text)

input()
wd.quit()
