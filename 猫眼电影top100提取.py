from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://m.maoyan.com/asgard/board/4")
    divs=page.locator('//div[@class="board-card clearfix"]')
    for div in divs.all():
        item=div.inner_text()
        print(item)
        for i in range(1,2000,200):
            page.mouse.wheel(delta_x=0, delta_y=i)
            page.wait_for_timeout(50)
            img=div.locator("//img").get_attribute("src")
        print(img)

