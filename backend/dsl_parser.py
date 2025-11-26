# dsl_parser.py - 改进版解析器
# 能自动找到身边的文件，不再迷路

import os

def parse_dsl(file_path):
    """
    读取 DSL 脚本文件，解析成字典。
    """
    scenes = {}
    current_scene_name = None 

    # --- 改进点：打印一下它到底在哪个路径找文件，方便排错 ---
    print(f"[调试信息] 正在寻找文件路径: {file_path}")

    if not os.path.exists(file_path):
        print(f"❌ 错误：找不到文件。请确认文件 {file_path} 是否真实存在？")
        return None

    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('//'):
                continue

            parts = line.split()
            command = parts[0]

            if command == 'SCENE':
                current_scene_name = parts[1]
                scenes[current_scene_name] = {'say': '', 'transitions': []}
            
            elif command == 'SAY':
                text = line[3:].strip().strip('"')
                if current_scene_name:
                    scenes[current_scene_name]['say'] = text

            elif command == 'IF_INTENT':
                intent_name = parts[1]
                next_scene = parts[3]
                if current_scene_name:
                    scenes[current_scene_name]['transitions'].append({
                        'intent': intent_name,
                        'next_scene': next_scene
                    })

    return scenes

# --- 测试代码 ---
if __name__ == '__main__':
    # === 魔法修改开始 ===
    # 获取当前这个 python 文件所在的文件夹路径
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 把文件夹路径和文件名拼起来，组成绝对路径
    # 这样不管你在哪运行命令，它都能找到文件
    script_file = os.path.join(current_dir, "bot_script.dsl")
    # === 魔法修改结束 ===
    
    print(f"正在尝试读取剧本...")
    result = parse_dsl(script_file)
    
    if result:
        print("\n✅ 恭喜！解析成功！电脑读懂的结构如下：")
        start_scene = result.get('Start')
        if start_scene:
            print(f"【Start 场景】")
            print(f"机器人说: {start_scene['say']}")
            print(f"跳转规则: {start_scene['transitions']}")
        else:
            print("注意：剧本里好像没有 Start 场景？")
            
        print("\n(老花镜修复完毕！)")