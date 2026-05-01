import requests
headers={"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
         "cookie":"csrftoken=KyPprKsFZgPYC0BoOMnJgA9Qs5J04GqZ; Hm_lvt_d8ac74031a6495039421daa89265b01d=1758028576,1758161778; HMACCOUNT=26E66C69672BA37D; Hm_lpvt_d8ac74031a6495039421daa89265b01d=1758162028",
         "referer":"https://www.xfz.cn/"
}
for i in range(1,20):
    url=f"https://www.xfz.cn/api/website/articles/?p={i}&n=20&type="
    resp=requests.get(url,headers=headers)
    data=resp.json()
    print(data["data"])
    for d in data["data"]:
        title=d["title"]
        photo=d["photo"]
        author=d["author"]
        print(title)
        print(photo)
        print(author)