from flask import * # 파이선 라이브러리 불러오기(flask 전부)
import os 

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('home.html')

app.run(debug = True)   