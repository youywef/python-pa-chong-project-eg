import json
import time
from datetime import datetime
from selenium import webdriver#启动浏览器
from selenium.webdriver.chrome.service import Service#管理浏览器的驱动
from selenium.webdriver.chrome.options import Options#设置浏览器的启动参数
from selenium.webdriver.common.by import By#定义“定位网页元素”的的方式
from selenium.webdriver.common.action_chains import ActionChains#模拟鼠标/见爬满的操作
from selenium.webdriver.common.keys import Keys#模拟键盘按键
from selenium.webdriver.support.select import Select#处理网页的下拉选择框
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC#这两个通常搭配使用“智能等待”核心
class GetTick:
    def __init__(self):
        # ========== 修复1：路径加 r，取消转义警告 ==========
        with open(r'D:\PythonProject\pachong\练习\password_12306.json', 'r', encoding='utf-8') as f:
            user = json.loads(f.read())
            self.password = user['password']
            self.username = user['username']

        self.loging_url = 'https://kyfw.12306.cn/otn/resources/login.html'
        self.departure_time = '2026-2-9'
        self.departure_station = '绵阳'
        self.arrival_station = '乐坝'
        self.train_num = 'D1811'
        self.seat_type = '二等座'

        # 你的原始时间字符串
        self.scheduled_time_str = '2026-2-8 19:40:00'

        self.scheduled_time = datetime.strptime(self.scheduled_time_str, '%Y-%m-%d %H:%M:%S')
        self.scheduled_time_strip = self.scheduled_time.strftime('%Y-%m-%d %H:%M:%S')

    # 定时模块
    def timing(self):
        flag=True
        # ========== 修复4：时间相减必须用 datetime 对象，不能用字符串 ==========
        while True:
            diff_time = (self.scheduled_time - datetime.now()).seconds
            if diff_time>60:
                print(f'当前时间：,{datetime.now()},等待中...')
                time.sleep(10)
            elif diff_time<30:
                print('抢票时间不足将退出')
                flag=False
                break
            else:
                print('还有60秒进入抢票系统')
                break
        return flag
    # 登录模块
    def loging(self):
        browser.get(self.loging_url)
        pass

    # 保存登录
    def stay_loging(self):
        pass
    def run(self):
        self.timing()
        self.loging()


# 主程序运行
if __name__ == '__main__':
    service = Service(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
    opt =Options()
    opt.page_load_strategy='eager'
    opt.debugger_address='127.0.0.1:9222'
    browser = webdriver.Chrome(service=service, options=opt)#实例化浏览器
    get_ticket = GetTick()
    get_ticket.timing()