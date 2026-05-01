import requests
import re
import time
from datetime import datetime
import json
from urllib.parse import urlparse

# 配置项
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
COOKIE = "buvid3=50DF2191-3830-0213-9F11-7D24A5C1A9EB23963infoc; b_nut=1772463323; bsource=search_baidu"  # 可选：爬取受限时填写自己的B站cookie

# 请求头配置
headers = {
    "User-Agent": USER_AGENT,
    "Cookie": COOKIE
}


def extract_bv_from_url(url):
    """
    从B站视频URL中提取BV号
    支持的URL格式：
    - https://www.bilibili.com/video/BV1xx411c7m9/
    - https://b23.tv/BV1xx411c7m9
    - https://www.bilibili.com/video/BV1xx411c7m9?share_source=copy_web
    """
    # 正则匹配BV号（BV开头 + 10位字母/数字）
    bv_pattern = re.compile(r'BV[a-zA-Z0-9]{10}')
    match = bv_pattern.search(url)

    if match:
        return match.group()
    else:
        # 处理b23.tv短链接（需要先请求获取真实链接）
        if "b23.tv" in url:
            try:
                # 禁用重定向，获取真实链接
                response = requests.get(url, headers=headers, allow_redirects=False, timeout=10)
                if response.status_code == 302:
                    real_url = response.headers.get("Location", "")
                    return extract_bv_from_url(real_url)
            except Exception as e:
                print(f"解析b23.tv短链接失败：{e}")

        print("无法从URL中提取BV号，请检查链接格式")
        return None


def get_video_info(bv_id):
    """
    获取视频基础信息：标题、时长、发布时间、播放量、点赞数
    """
    if not bv_id:
        return None

    # 补充Referer头，避免请求被拦截
    headers["Referer"] = f"https://www.bilibili.com/video/{bv_id}/"

    # 视频信息接口
    url = f"https://api.bilibili.com/x/web-interface/view?bvid={bv_id}"
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # 抛出HTTP错误
        data = response.json()

        if data["code"] != 0:
            print(f"获取视频信息失败：{data['message']}")
            return None

        # 提取核心字段
        video_data = data["data"]
        info = {
            "标题": video_data["title"],
            "时长(秒)": video_data["duration"],
            "发布时间": datetime.fromtimestamp(video_data["pubdate"]).strftime("%Y-%m-%d %H:%M:%S"),
            "播放量": video_data["stat"]["view"],
            "点赞数": video_data["stat"]["like"]
        }
        return info

    except requests.exceptions.RequestException as e:
        print(f"请求视频信息出错：{e}")
        return None


def get_video_comments(bv_id, page_num=5):
    """
    获取视频评论，默认爬取前5页
    """
    comments = []
    if not bv_id:
        return comments

    # 先获取视频aid（评论接口需要）
    video_info_url = f"https://api.bilibili.com/x/web-interface/view?bvid={bv_id}"
    try:
        response = requests.get(video_info_url, headers=headers, timeout=10)
        aid = response.json()["data"]["aid"]
    except Exception as e:
        print(f"获取视频aid失败：{e}")
        return comments

    for page in range(1, page_num + 1):
        comment_url = f"https://api.bilibili.com/x/v2/reply/main?mode=3&oid={aid}&pn={page}&ps=20"
        try:
            response = requests.get(comment_url, headers=headers, timeout=10)
            response.raise_for_status()
            data = response.json()

            if data["code"] != 0:
                print(f"获取第{page}页评论失败：{data['message']}")
                break

            # 提取评论内容
            comment_list = data["data"].get("replies", [])
            if not comment_list:
                break  # 没有更多评论

            for comment in comment_list:
                comments.append(comment["content"]["message"])

            time.sleep(1)  # 延迟，避免请求过快被限制

        except requests.exceptions.RequestException as e:
            print(f"请求第{page}页评论出错：{e}")
            continue

    return comments


def clean_comments(comments):
    """
    清洗评论数据：去表情、去重、过滤广告
    """
    # 正则匹配表情符
    emoji_pattern = re.compile(
        "["
        u"\U0001F600-\U0001F64F"  # 表情符号
        u"\U0001F300-\U0001F5FF"  # 符号&象形图
        u"\U0001F680-\U0001F6FF"  # 交通&地图符号
        u"\U0001F1E0-\U0001F1FF"  # 国旗
        u"\U00002500-\U00002BEF"  # 各种符号
        u"\U00002702-\U000027B0"
        u"\U000024C2-\U0001F251"
        u"\U0001f926-\U0001f937"
        u"\U00010000-\U0010ffff"
        u"\u2640-\u2642"
        u"\u2600-\u2B55"
        u"\u200d"
        u"\u23cf"
        u"\u23e9"
        u"\u231a"
        u"\u3030"
        u"\ufe0f"
        "]+",
        re.UNICODE
    )

    # 广告关键词（可扩展）
    ad_keywords = ["加微", "微信", "QQ", "代购", "推广", "引流", "广告", "刷单", "返利", "链接", "二维码"]

    cleaned = []
    seen = set()  # 去重集合

    for comment in comments:
        # 1. 去除表情和多余空格
        clean_comment = emoji_pattern.sub("", comment).strip()
        # 过滤空评论
        if not clean_comment:
            continue
        # 2. 去重
        if clean_comment in seen:
            continue
        seen.add(clean_comment)
        # 3. 过滤广告
        if any(keyword in clean_comment for keyword in ad_keywords):
            continue
        cleaned.append(clean_comment)

    return cleaned


if __name__ == "__main__":
    # 1. 输入B站视频URL
    video_url = input("请输入B站视频的完整URL：").strip()

    # 2. 提取BV号
    bv_id = extract_bv_from_url(video_url)
    if not bv_id:
        exit(1)
    print(f"提取到的BV号：{bv_id}\n")

    # 3. 获取视频基础信息
    video_info = get_video_info(bv_id)
    if video_info:
        print("=== 视频基础信息 ===")
        for key, value in video_info.items():
            print(f"{key}: {value}")

    # 4. 获取原始评论
    print("\n=== 原始评论（前5条）===")
    raw_comments = get_video_comments(bv_id)
    if raw_comments:
        for i, comment in enumerate(raw_comments[:5]):
            print(f"{i + 1}. {comment}")
    else:
        print("未获取到评论")

    # 5. 清洗评论
    print("\n=== 清洗后的评论（前5条）===")
    cleaned_comments = clean_comments(raw_comments)
    if cleaned_comments:
        for i, comment in enumerate(cleaned_comments[:5]):
            print(f"{i + 1}. {comment}")
    else:
        print("清洗后无有效评论")

    # 6. 保存数据
    with open("bilibili_video_data.json", "w", encoding="utf-8") as f:
        json.dump({
            "video_url": video_url,
            "bv_id": bv_id,
            "video_info": video_info,
            "cleaned_comments": cleaned_comments
        }, f, ensure_ascii=False, indent=4)
    print("\n数据已保存到 bilibili_video_data.json 文件中")