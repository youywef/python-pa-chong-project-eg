from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.taobao.com/wow/z/tbhome/pcsem/alimama?refpid=mm_26632258_3504122_32538762&keyword=%E5%A4%A9%E7%8C%AB%E5%95%86%E5%9F%8E%E7%BD%91%E9%A1%B5&bc_fl_src=tbsite_NOX36458&channelSrp=baiduSomama&bd_vid=8203592607363227636&clk1=c3fdf84a1e0a59dc69dc1eb240cc9015&upsId=c3fdf84a1e0a59dc69dc1eb240cc9015")
    page.locator('//*[@id="q"]').type("bigbang")
    page.locator('//button[@type="submit"]').click()
    page.wait_for_timeout(3000)
    ass=page.locator('//div[@id="search-content-leftWrap"]/div[2]/div/div/a')
    for i in ass.all():
        print(i.inner_text())
        title=i.locator('//div[contains(@class,"title")]/span').inner_text()
        print(title)



