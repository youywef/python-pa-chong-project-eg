import requests
import time
url="https://openapiv5.ketangpai.com//UserApi/login"#headers里的url
#请求头
headers={
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "referer":"https://www.ketangpai.cn/",
    "token":"bedac5291b8022b3f4c194e8433eebe88d08f712d227f1535d677bf16dd13438"
}
#参数
data={
"code": "",
"email": "1940343148@qq.com",
"encryption": "1",
"mobile": "",
"password": "0FRKMim9A9BaG1rCzB0cnQ==",
"remember": "0",
"reqtimestamp": "int(time.time()*1000)",#时间模块的时间戳的转换，转换为现在的时间
"type": "login"
}
resp=requests.post(url,headers=headers,json=data)#responce里的type为json就要用json
print(resp.json())#responce里的type为json就要用json