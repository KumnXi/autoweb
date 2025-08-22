from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
import time

options = Options()
wd = webdriver.Edge(options=options)
wd.implicitly_wait(10)

wd.get("https://glados.rocks")

wd.add_cookie( {"name": "koa:sess", "value": "eyJ1c2VySWQiOjUzMTkwMSwiX2V4cGlyZSI6MTc3ODQ5ODI2MDc1MywiX21heEFnZSI6MjU5MjAwMDAwMDB9"})
wd.add_cookie({"name": "koa:sess.sig", "value": "ASY8m9Qydvt7zR-wAOqwBDEMYQo"})

wd.refresh()  # 刷新页面，应用 Cookie

time.sleep(5)  # 等待5秒钟以便观察效果

wd.find_element(By.XPATH, "//a[@class='w-full flex items-center justify-center px-8 py-3 border border-transparent text-base leading-6 font-medium rounded-md text-blue-600 bg-white hover:text-blue-500 focus:outline-none focus:shadow-outline-blue transition duration-150 ease-in-out md:py-4 md:text-lg md:px-10']").click()  # 点击登录按钮

elements = wd.find_elements(By.XPATH, "//div[@class='ui one column grid'][@style='margin-top: 5px;']")
if len(elements) >= 15:
    elements[14].click()  # 下标从0开始，第15个是14
else:
    print(f"实际找到{len(elements)}个元素，无法点击第15个")
wd.find_element(By.XPATH,"//button[@class='ui positive button']").click()

elements = wd.find_elements(By.XPATH, "//div[@class='ui icon positive message']")

if elements:
    print("签到成功")
else:
    print("签到不成功")

input()
wd.quit()