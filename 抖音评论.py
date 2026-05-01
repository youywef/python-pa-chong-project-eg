from DrissionPage import ChromiumPage
from datetime import datetime
import csv
# 创建文件对象
f = open('data.csv', mode='w', encoding='utf-8', newline='')
# 字典写入方法
csv_writer = csv.DictWriter(f, fieldnames=['昵称', '地区', '日期', '内容'])
# 写入表头
csv_writer.writeheader()
# 实例化浏览器对象 (打开浏览器 )
dp = ChromiumPage()
# 监听数据包特征
dp.listen.start('aweme/v1/web/comment/list/')
# 访问网站
dp.get('https://www.douyin.com/video/7472034902272134452')
# 构建循环翻页
for page in range(1, 21):
    print(f'正在采集第{page}页的数据内容')
    # 等待数据包加载
    resp = dp.listen.wait()
    # 获取响应数据
    json_data = resp.response.body
    comments = json_data['comments']
    for index in comments:
        create_time = index['create_time']
        date = str(datetime.fromtimestamp(create_time))
        # 提取具体每条评论信息
        dit = {
            '昵称': index['user']['nickname'],
            '地区': index['ip_label'],
            '日期': date,
            '内容': index['text'],
        }
        # 写入数据
        csv_writer.writerow(dit)
        print(dit)
    # 定位底部元素标签
    tab = dp.ele('css:.Rcc71LyU')
    # 滑动
    dp.scroll.to_see(tab)
#可视化配置项
from pyecharts import options as opts
#可视化饼图
from pyecharts.charts import Pie
#可视化数据(随机生成)
from pyecharts.faker import Faker
#数据处理模块
import pandas as pd
# 读取csv文件
df = pd.read_csv('data.csv')
print(df.head())
x = df['地区'].value_counts().index.to_list()
y = df['地区'].value_counts().to_list()
print(x)
print(y)
c = (
    Pie()
    .add(
        "",
        [
            list(z)
            for z in zip(
                x,
                y,
            )
        ],
        center=["40%", "50%"],
    )
    .set_global_opts(
        # 设置标题
        title_opts=opts.TitleOpts(title="地区分布情况"),
        legend_opts=opts.LegendOpts(type_="scroll", pos_left="80%", orient="vertical"),
    )
    .set_series_opts(label_opts=opts.LabelOpts(formatter="{b}: {c}"))
    # 导出可视化效果保存html文件
    .render("地区分布情况.html")
)
print(Faker.choose())
print(Faker.values())
import pandas as pd
import numpy as np
#分词模块
import jieba
#词云模块
from wordcloud import WordCloud
#图像处理模块
from PIL import Image
#读取csv文件
df = pd.read_csv('data.csv')
content = ' '.join([str(i) for i in df['内容']])
string = ' '.join(jieba.lcut(content))
#配置图像
py = np.array(Image.open('python.png'))
print(string)
#词云配置
wc = WordCloud(
    background_color='white',
    height=700,
    width=1000,
    font_path='msyh.ttc',
    stopwords={'了', '的', '是', '我', '都', '就是', '也', '有', '就', '在', '那', '啊', '真的', '只有'},
    mask=py
)
wc.generate(string)
wc.to_file('py.png')

