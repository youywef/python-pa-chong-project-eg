import requests
url="https://thirdqq.qlogo.cn/g?b=sdk&k=IZaP9liciazmKyNkgOBklO3g&kti=aFvKUBHyHcI&s=140&t=1750827802"
resp=requests.get(url)
resp.encoding="utf=8"
with open("qqtouxian.jpg", mode="wb")as f:
    f.write(resp.content)