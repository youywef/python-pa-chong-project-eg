import requests
from lxml import etree
import json
shuju=[]
url="https://www.dytt8899.com/"
headers = {
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "referer":"https://www.dytt8899.com/"
}
resp=requests.get(url,headers=headers)
resp.encoding='gbk'
html=etree.HTML(resp.text)
lis=html.xpath('//div[@class="co_content222"]/ul/li')
for i in lis:
    title=i.xpath('.//a/text()')
    href=i.xpath('a/@href')
    data={
        "title":title,
        "href":href,
    }
    shuju.append(data)
    print(shuju)
with open("天堂电影.txt", 'w', encoding='utf-8') as f:
    content=json.dumps(shuju,ensure_ascii=False)
    f.write(content)


