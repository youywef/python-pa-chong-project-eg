from DrissionPage import ChromiumPage
import csv
import time
f=open('data.csv', mode='w', encoding='utf-8', newline='')
csv_writer=csv.DictWriter(f,fieldnames=[
    '昵称',
    '评论'])
csv_writer.writeheader()
dp=ChromiumPage()#实例化浏览器
dp.listen.start('comment/list/')
dp.get('https://www.douyin.com/jingxuan?modal_id=7580646125934349568')
resp=dp.listen.wait()
#获取相应数据
json_data=resp.response.body
comments=json_data['comments']
for comment in comments:
    dit={
        '昵称':comment['user']['nickname'],
        '评论':comment['text'],
        '回复':comment['reply_comment_total']
    }
    csv_writer.writerow(dit)
    if comment['reply_comment_total']!=0:
        print(f'展开{comment["reply_comment_total"]}条回复')
        dp.ele('css:.f8nOLNQF').click()
        for num in range(1,6):

            #监听新的接口加载
            resp_=dp.listen.wait(timeout=5)
            reply_json=resp_.response.body
            for index in reply_json["comment"]:
                reply_dit={
                    '昵称':index['user']['nickname'],
                    '评论':index['text'],
                    '回复':index['reply_comment_total']
                }
                csv_writer.writerow(reply_dit)
                print(reply_dit)
        print(dit)