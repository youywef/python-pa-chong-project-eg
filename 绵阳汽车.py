import requests
from lxml import etree
url="https://mianyang.58.com/ershouche/pn2/?spm=u-2few7p4vh988mb62t1.2few8w827wgt4eurg.kd_565038924287.cr_70891160760.ac_25936250.cd_9136295926622053583&listfrom=dspadvert&needHpCityTest=true&utm_source=sem-esc-baidu-pc&PGTID=0d30001d-0042-14fb-1b06-cc1a56f7ad16&ClickID=104"
headers={
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36"
}
#https://mianyang.58.com/ershouche/pn2/?spm=u-2few7p4vh988mb62t1.2few8w827wgt4eurg.kd_565038924287.cr_70891160760.ac_25936250.cd_9136295926622053583&listfrom=dspadvert&needHpCityTest=true&utm_source=sem-esc-baidu-pc&PGTID=0d30001d-0042-14fb-1b06-cc1a56f7ad16&ClickID=104
resp=requests.get(url,headers=headers)
html=etree.HTML(resp.content.decode())
divs=html.xpath('//div[@class="info--wrap"]')
for div in divs:
    name=div.xpath('.//span[@class="info_link"]/text()')
    print(name)
    
