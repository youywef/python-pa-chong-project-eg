from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.zq12369.com/environment.php?order=desc&tab=rank")
    trs=page.locator('//*[@id="rank1"]//tr')
    data=trs.all_inner_texts()
    for item in data:
        print(item)
    page.locator('//*[@id="myTab"]/li[2]/a').click()
    data=page.locator('//*[@id="rank2"]/table/tbody]//tr')
    a=data.all_inner_texts()
    for items in a:
        print(items)
