from selenium import webdriver
from selenium.webdriver.common.by import By

wd = webdriver.Edge()

wd.implicitly_wait(10)

wd.get('https://www.byhy.net/cdn2/files/selenium/sample3.html')
window1 = wd.current_window_handle#获取当前窗口句柄
# 点击打开新窗口的链接
link = wd.find_element(By.TAG_NAME, "a")
link.click()

for window in wd.window_handles:
    wd.switch_to.window(window)# 切换到新窗口
    if wd.title == "必应":#判断当前窗口标题是否为必应
        break

wd.find_element(By.CSS_SELECTOR,'#sb_form_q').send_keys('selenium\n')#输入框输入selenium
# wd.title属性是当前窗口的标题栏 文本
print(wd.title)

wd.close()#关闭当前窗口

wd.switch_to.window(window1)#切换回原来的窗口
print(wd.title)

input()
wd.quit()