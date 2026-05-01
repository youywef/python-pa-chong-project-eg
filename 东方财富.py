import requests
url="https://push2.eastmoney.com/api/qt/clist/get?pn=1&pz=6&po=1&np=1&ut=13697a1cc677c8bfa9a496437bfef419&fltt=2&invt=2&fid=f26&fs=m:0+t:6+f:8,m:0+t:13+f:8,m:0+t:80+f:8,m:1+t:2+f:8,m:1+t:23+f:8,m:0+t:81+s:262144&fields=f1,f2,f3,f4,f12,f13,f14,f26,f152,f293&"
headers={
    "user-agent":"Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "referer":"https://stock.eastmoney.com/newstock.html"
}
resp=requests.get(url,headers=headers)
result=resp.json()['data']['diff']
for item in result:
    name=item['f14']
    daima=item['f12']
    print({'公司名称':name,'股份代码':daima})