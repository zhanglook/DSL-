# app.py - 这是我们的后厨总管
from flask import Flask, jsonify

app = Flask(__name__)

# 这是一个测试窗口
@app.route('/')
def hello():
    return "后厨正常运转中！Hello from Backend!"

if __name__ == '__main__':
    # 启动服务器
    app.run(debug=True, port=5000)