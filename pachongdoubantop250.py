import requests
from lxml import etree
all_data=[]
for i in range(0,250,25):
    url=f"https://movie.douban.com/top250?start={i}&filter="
    headers={
        "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36"
    }
    resp=requests.get(url,headers=headers)
    page=etree.HTML(resp.text)
    lis=page.xpath('//*[@id="content"]/div/div[1]/ol/li')
    for li in lis:
        movie=li.xpath('.//span[@class="title"][1]/text()')
        person=li.xpath('.//div[@class="bd"]/div/span[4]/text()')
        score=li.xpath('.//span[@class="rating_num"]/text()')
        href=li.xpath('.//div[@class="hd"]/a/@href')
        with open("pachongdoubantop250.txt", 'w', encoding='utf-8') as f:
            all_data.append({ #先收集所有数据
                'movie': movie,
                'person': person,
                'score': score,
                'href': href
            })
        with open("pachongdoubantop250.txt", 'w', encoding='utf-8') as f:# 所有数据收集完成后，一次性写入文件
            for item in all_data:
                f.write(f"电影名称: {item['movie']}\n")
                f.write(f"评价人数: {item['person']}\n")
                f.write(f"评分: {item['score']}\n")
                f.write(f"链接: {item['href']}\n")

        print("完成")

