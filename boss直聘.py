from playwright.sync_api import sync_playwright
import time
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://m.zhipin.com/job_detail/?query=%E6%95%B0%E6%8D%AE%E5%88%86%E6%9E%90&city=101270400&industry=&position=")
    page.wait_for_timeout(1000)
    lis=page.locator('//li[@class="item"]')
    for li in lis.all():
        print(li.inner_text())