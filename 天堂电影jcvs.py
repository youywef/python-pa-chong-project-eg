import requests
from lxml import etree
import csv
s=""
url="https://www.dytt8899.com/"
headers = {
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "referer":"https://www.dytt8899.com/"
}
resp=requests.get(url,headers=headers)
resp.encoding='gbk'
html=etree.HTML(resp.text)
lis=html.xpath('//div[@class="co_content222"]/ul/li')
with open("天堂电影.csv", 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    for i in lis:
        title=i.xpath('.//a/text()')
        href=i.xpath('a/@href')
        full_url=url+s.join(href)#字符串和列表的组合，join
        print(full_url)
        data={
            "title":title,
            "full_href":full_url
        }
        w.writerow(data.values())





