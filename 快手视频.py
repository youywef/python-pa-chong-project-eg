import subprocess
import time
from playwright.sync_api import sync_playwright
import random
import json
import jsonpath
headers = {
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "referer":"ttps://www.kuaishou.com/profile/3x5f98xz8afw4ks",
    "cookie":"kpf=PC_WEB; clientid=3; did=web_a1917a67422fbcdd1ee0894c15bf8987; kwpsecproductname=kuaishou-vision; kwssectoken=djU7FoCub3qIZLO09qMFDHDkXSE83AD1jOw7Lg/qDzIAdIoXvr+fy1A0CRveyB2ZRNBQKb0pmpGVlrZhCdhUEA==; kwscode=221e9b74fd391ece5b7009f34d24ccb1e330605d70e7fcab17150fd8c6f4f944; kwfv1=PnGU+9+Y8008S+nH0U+0mjPf8fP08f+98f+nLlwnrIP9+Sw/ZFGfzY+eGlGf+f+e4SGfbYP0QfGnLFwBLU80mYGAPAw/mY8eGUGAG9Gf+jPALMP9rE+nLM+nHUPecFwnPIwe8SG/HFP0bSG0rlPeDFGAZAw/PUP9Qj8nGlwemDG0L7PnHF+e4SwezY+nHE+9cAG/PF+fPhwB8D8eGAP9bf+Z==; kpn=KUAISHOU_VISION"
}
#启动浏览器，并开放远程调试服务的端口
#subprocess.Popen(r'"C:\Program Files\Google\Chrome\Application\chrome.exe"  --remote-debugging-port=7899')#浏览器的路径和参数
# chrome_path='"C:\Program Files\Google\Chrome\Application\chrome.exe"'
chrome_path=r'C:\Users\许鑫坤\Desktop\123\Chrome\Chrome\App\chrome.exe'
debug_prot='--remote-debugging-port=9222'#固定参数后面的值自己可以改
cmd=f'{chrome_path} {debug_prot}'#把他们拆分为两个
subprocess.Popen(cmd,shell=True)
time.sleep(3)
def handle_response(response):
    if response.url=="https://www.kuaishou.com/graphql":
        body=response.body().decode()
        datas=json.loads(body)
        photo_list=jsonpath.jsonpath(datas,'$..photoUrl')
        print(photo_list)
        CMD=f'you-get{photo_list}'
        subprocess.Popen(CMD,shell=True)
        #filename=photo_list.split('?')[0][-30]
        #with open(filename,'wb') as f:
           # f.write(filename.content)
with sync_playwright() as p:
    browser=p.chromium.connect_over_cdp("http://localhost:9222")
    page=browser.contexts[0].pages[0]
    page.on('response', handle_response)
    page.goto("https://www.kuaishou.com/profile/3x5f98xz8afw4ks")
    for i in range(20):
        page.mouse.wheel(delta_x=0,delta_y=random.randint(200,400))
        page.wait_for_timeout(1000)