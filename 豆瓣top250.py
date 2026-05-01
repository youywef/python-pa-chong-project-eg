from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    browser=p.chromium.launch(headless=False)#启动谷歌浏览器headless=false显示窗口
    page=browser.new_page()#创建页面
    for i in range(1,250,25):
        page.goto(f"https://movie.douban.com/top250?start={i}&filter=")
        time.sleep(1)
        lis=page.locator('//ol[@class="grid_view"]/li')#定位xpath
        data=lis.all_inner_texts()#all_inner_texts()获取所有文本
        for l in data:
            print(l)
