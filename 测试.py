from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

# 配置Chrome选项，连接已启动的Chrome
opt = Options()
opt.add_experimental_option("debuggerAddress", "127.0.0.1:9222")

# 无需配置Service，直接连接已启动的Chrome
try:
    browser = webdriver.Chrome(options=opt)
    print("成功连接到已启动的Chrome！")

    # 访问12306
    browser.get("https://www.12306.cn/index/index.html")
    time.sleep(5)
    print("成功访问12306官网！")

    # 后续抢票逻辑写在这里...

    browser.quit()
except Exception as e:
    print(f"连接失败：{e}")