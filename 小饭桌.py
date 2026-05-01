import requests
import json
lists=[]
for n in range(1,2):
    url=f"https://www.xfz.cn/api/website/articles/?p={n}&n=20&type="
    headers={
        "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
        "x-requested-with":"MLHttpRequest",
        "referer":"https://www.xfz.cn/"
    }
    resp=requests.get(url,headers=headers)
    result=resp.json()
    for item in result['data']:#要一层一层的找
         title=item['title'],
         time=item['time'],
         photo=item['photo'],
         author=item['author']['authors'],
         data={
             "title":item['title'],
             "time":item['time'],
             "photo":item['photo'],
         }
         lists.append(data)
with open("小饭桌.json", "w", encoding="utf-8") as f:
    content=json.dumps(lists,ensure_ascii=False)#将python数据转换为json数据
    f.write(content)