from flask import * # 파이선 라이브러리 불러오기(flask 전부)
import os 

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('home.html')

@app.route("/test")
def test():
    return render_template('test.html')

@app.route("/result")
def result():
    mbti_result = "ESTJ"
    scores = {
            'E': 4,
            'I': 1,
            'S': 3,
            'N': 2,
            'T': 4,
            'F': 2,
            'J': 3,
            'P': 1
        }
    return render_template('result.html',scores = scores,mbti_result = mbti_result)

app.run(debug = True)   