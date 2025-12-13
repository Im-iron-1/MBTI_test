from flask import * # 파이선 라이브러리 불러오기(flask 전부)
from questions import questions
app = Flask(__name__)
app.secret_key = '米津玄師'

@app.route("/")
def home():
    return render_template('home.html')

@app.route('/start_test')
def start_test():
    session['current_question'] = 0
    session['scores'] = {
            'E': 0,
            'I': 0,
            'S': 0,
            'N': 0,
            'T': 0,
            'F': 0,
            'J': 0,
            'P': 0
    }
    return redirect(url_for('test'))

@app.route("/test")
def test():
    if 'current_question' not in session:
        return redirect(url_for('home'))
    current_question_num = session['current_question']
    question_data = questions[current_question_num]
    return render_template('test.html',question_num = current_question_num + 1,question_data=question_data,total_question_num=len(questions))

@app.route("/result")
def result():
    mbti_result = "ESTJ"
    scores = {
            'E': 4,
            'I': 1,
            'S': 3,
            'N': 2,
            'T': 4,
            'F': 1,
            'J': 5,
            'P': 0
        }
    return render_template('result.html',scores = scores,mbti_result = mbti_result)

if __name__=='__main__':
    app.run(debug = True)   
    
# mbti 16개 설명
# 코드 복습