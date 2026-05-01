import requests
url="https://m.bg60.cc/user/action.html"
headers={
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "referer":"https://m.bg60.cc/user/bookcase.html",
    "x-powered-by":"PHP/7.4.33"
}
data={
    "action":"login",
"username":"19915956583",
"password":"XXk20050616",
}
resp=requests.post(url,headers=headers,data=data)
print(resp.text)
