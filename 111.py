from DrissionPage import Chromium
import time

browser = Chromium()
tab = browser.new_tab()
tab.get('https://www.tianqihoubao.com/lishi/chengdu/month/202107.html')
tab.wait(3)
for i in range(4):
    tab.scroll.down(500)
    time.sleep(0.5)
tab.scroll.to_bottom()
time.sleep(1)

trs = tab.eles("x:/html/body/div/div[2]/div[1]/div[6]/table/tbody/tr")

for tr in trs:

    time_text = tr.ele('x:./td/a').text
    wendu = tr.ele('x:./td[3]/span').text
    print(time_text, wendu)
