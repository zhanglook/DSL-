# test_client.py - 模拟前端，测试能不能跟机器人聊天
import requests

url = "http://127.0.0.1:5000/chat"

def talk_to_bot(text):
    print(f"我说: {text}")
    # 发送数据给后端
    try:
        response = requests.post(url, json={"msg": text, "user_id": "test_user"})
        data = response.json()
        print(f"机器人回: {data['reply']}")
        print("-" * 30)
    except Exception as e:
        print("连接失败，请确保 app.py 正在运行！")

# 开始测试
print("=== 开始对话测试 ===")
# 1. 刚进来，什么都不说，应该会收到欢迎语
talk_to_bot("") 

# 2. 说我要修电视
talk_to_bot("俺家电视坏了，想修一下")

# 3. 提供型号
talk_to_bot("型号是索尼大彩电888")

# 4. 结束
talk_to_bot("没事了，再见")