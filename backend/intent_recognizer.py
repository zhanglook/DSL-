# intent_recognizer.py - 意图识别模块
# 这是一个"接口"，以后我们要在这里接入真正的大模型 (LLM)

import random

def get_intent(user_input, intent_list):
    """
    输入: 
        user_input: 用户说的话 (比如 "我要修电视")
        intent_list: 当前场景下允许的意图列表 (比如 ['Report_Fault', 'Check_Order'])
    输出: 
        识别出的意图 (必须是 intent_list 里的一个)
    """
    
    print(f"\n[翻译官正在思考] 用户说: '{user_input}'")
    print(f"[翻译官正在思考] 可选意图: {intent_list}")

    # --- 临时实习生模式 (模拟 AI) ---
    # 这里我们用简单的关键词匹配来模拟 AI，以后会替换成真正的 API 调用
    
    if "修" in user_input or "坏" in user_input:
        best_match = "Report_Fault"
    elif "单" in user_input or "查" in user_input:
        best_match = "Check_Order"
    elif "型号" in user_input or "是" in user_input:
        # 假设只要用户说话长一点，就是在提供信息
        best_match = "Provide_Info"
    elif "不" in user_input or "再见" in user_input:
        best_match = "Quit"
    else:
        # 如果实在听不懂，就默认选列表里的第一个，防止程序报错
        best_match = intent_list[0] if intent_list else None

    # 只有当识别出的意图在当前场景允许的列表里，才有效
    if best_match in intent_list:
        print(f"[翻译官结果] 识别为: {best_match}")
        return best_match
    else:
        print(f"[翻译官结果] 没听懂，瞎猜一个: {intent_list[0]}")
        return intent_list[0]

# --- 测试代码 ---
if __name__ == '__main__':
    # 假装测试一下
    print("--- 测试开始 ---")
    
    # 场景1：主菜单
    choices = ['Report_Fault', 'Check_Order']
    print(f"测试1: '我想修一下电视' -> {get_intent('我想修一下电视', choices)}")
    
    # 场景2：查订单
    print(f"测试2: '查查我的单号' -> {get_intent('查查我的单号', choices)}")
    
    print("--- 测试结束 ---")