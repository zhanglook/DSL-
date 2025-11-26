# app.py - 智能客服的后端总控程序
from flask import Flask, request, jsonify
import os

# 引入我们的两个帮手
import dsl_parser
import intent_recognizer

app = Flask(__name__)

# --- 1. 系统启动时的准备工作 ---
# 找到当前文件夹里的剧本文件
current_dir = os.path.dirname(os.path.abspath(__file__))
script_path = os.path.join(current_dir, "bot_script.dsl")

# 让解析器读取剧本，存到内存里
print("正在加载剧本...")
SCENES_DATA = dsl_parser.parse_dsl(script_path)
print("剧本加载完成！")

# 用来记住每个用户的状态（因为可能有好几个人同时在跟机器人聊天）
# 格式: { '用户ID': '当前场景名' }
user_sessions = {}

# --- 2. 定义聊天接口 ---
@app.route('/chat', methods=['POST'])
def chat():
    # 获取前端发来的数据
    data = request.json
    user_input = data.get('msg', '')
    user_id = data.get('user_id', 'guest') # 默认用户叫 guest

    # 1. 获取用户当前在哪一页（如果第一次来，就默认在 Start）
    current_scene_name = user_sessions.get(user_id, 'Start')
    
    # 获取当前场景的详细信息
    current_scene_info = SCENES_DATA.get(current_scene_name)

    # 如果剧本里没这一页，这就出大问题了，重置到开始
    if not current_scene_info:
        current_scene_name = 'Start'
        current_scene_info = SCENES_DATA['Start']

    # --- 核心逻辑开始 ---
    
    # 找出当前场景下，允许跳转的意图有哪些？
    # 比如：在主菜单，只允许识别 Report_Fault 和 Check_Order
    allowed_transitions = current_scene_info['transitions']
    allowed_intents = [t['intent'] for t in allowed_transitions]

    # 2. 只有当用户说了话，且当前场景有跳转规则时，才去识别意图
    next_scene_name = current_scene_name # 默认还是停留在当前页
    
    if user_input and allowed_intents:
        # 呼叫翻译官！
        recognized_intent = intent_recognizer.get_intent(user_input, allowed_intents)
        
        # 根据识别结果，查找下一页去哪里
        for t in allowed_transitions:
            if t['intent'] == recognized_intent:
                next_scene_name = t['next_scene']
                break
    
    # 3. 更新用户的状态，翻到下一页
    user_sessions[user_id] = next_scene_name
    
    # 4. 获取下一页机器人该说的话
    next_scene_info = SCENES_DATA.get(next_scene_name)
    bot_reply = next_scene_info['say']

    # --- 核心逻辑结束 ---

    # 把结果打包回传给前端
    return jsonify({
        "reply": bot_reply,
        "current_scene": next_scene_name
    })

# --- 3. 启动服务器 ---
if __name__ == '__main__':
    # 允许跨域访问（为了让前端网页能连上）
    from flask_cors import CORS
    CORS(app) 
    
    print(">>> 智能客服系统启动！等待连接...")
    app.run(debug=True, port=5000)