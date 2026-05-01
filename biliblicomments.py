import requests
from datetime import datetime
headers={
    "cookie":"buvid3=50DF2191-3830-0213-9F11-7D24A5C1A9EB23963infoc; b_nut=1772463323; bsource=search_baidu; _uuid=443629C7-68B4-39A5-C4CC-A59444A25411024327infoc; buvid4=CCD59C9B-42F0-4708-86AD-FCBCC483B97D24810-026030222-PviqSQD9VUoGmzfyMcAbyg%3D%3D; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzI3MjI1MjUsImlhdCI6MTc3MjQ2MzI2NSwicGx0IjotMX0.FsK0DYD_G4tXOwBsm4Ssa9M3VFHLADeJ6HvozwYWOpE; bili_ticket_expires=1772722465; buvid_fp=14866b6b4cd113d28d94b689fa5b683b; home_feed_column=5; browser_resolution=1707-979; CURRENT_FNVAL=4048; CURRENT_QUALITY=0; sid=769wdp00; rpdid=|(J~J)J~uR)l0J'u~~kRYJJJR; b_lsid=835C8681_19CAF0C5173",
    "referer":"ttps://www.bilibili.com/video/BV11vAzzkEts/?spm_id_from=333.1007.tianma.1-1-1.click",
    "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36"
}
url="https://api.bilibili.com/x/v2/reply/wbi/main?oid=116152139256501&type=1&mode=3&pagination_str=%7B%22offset%22:%22%22%7D&plat=1&seek_rpid=&web_location=1315875&w_rid=4f58ab504c830c1223fbf960cff56a15&wts=1772463345"
response=requests.get(url=url,headers=headers)
json_data=response.json()
replies=json_data['data']['replies']
for index in replies:
    ctime=index['ctime']
    date=str(datetime.fromtimestamp(ctime))
    dit={
        '昵称':index['member']['uname'],
        '性别':index['member']['sex'],
        '评论':index['content']['message'],
        '点赞':index['like'],
        '日期':date
    }
    print(dit)