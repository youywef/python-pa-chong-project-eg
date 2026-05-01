import requests
from lxml import etree

for i in range(1,50):
    url=f"https://www.sogou.com/sogou?query=%E7%BE%8E%E9%A3%9F&insite=wenwen.sogou.com&pid=sogou-wsse-a9e18cb5dd9d3ab4&rcer=&sessiontime=1755157493061&page={i}&ie=utf8"
    headers={
        "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36"
    }
    resp=requests.get(url,headers=headers)
    html=etree.HTML(resp.content.decode())
    divs=html.xpath('//div[@class="vrwrap"]')
    for div in divs:
        request=div.xpath('//h3[@class="vr-title  "]//text()')
        daan=div.xpath('//p[@class="star-wiki "]//text()')
        request="".join(request).strip().replace('\n','').replace('\t','').replace('\r','')
        daan="".join(daan).strip().replace('\n','')
        print(request,daan)




