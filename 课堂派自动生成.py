import requests

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://www.ketangpai.cn',
    'Pragma': 'no-cache',
    'Referer': 'https://www.ketangpai.cn/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36',
    'sec-ch-ua': '"Not;A=Brand";v="99", "Google Chrome";v="139", "Chromium";v="139"',
    'sec-ch-ua-mobile': '?1',
    'sec-ch-ua-platform': '"Android"',
}

json_data = {
    'email': '1940343148@qq.com',
    'password': '0FRKMim9A9BaG1rCzB0cnQ==',
    'remember': '0',
    'code': '',
    'mobile': '',
    'type': 'login',
    'encryption': 1,
    'reqtimestamp': 1755261871804,
}

response = requests.post('https://openapiv5.ketangpai.com//UserApi/login', headers=headers, json=json_data)
print(response.json())
# Note: json_data will not be serialized by requests
# exactly as it was in the original request.
#data = '{"email":"1940343148@qq.com","password":"0FRKMim9A9BaG1rCzB0cnQ==","remember":"0","code":"","mobile":"","type":"login","encryption":1,"reqtimestamp":1755261871804}'
#response = requests.post('https://openapiv5.ketangpai.com//UserApi/login', headers=headers, data=data)