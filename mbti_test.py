from flask import * # 파이선 라이브러리 불러오기(flask 전부)
from questions import questions
from mbti_type import mbti_types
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

@app.route("/test", methods=['GET', 'POST'])
def test():
    if 'current_question' not in session:
        return redirect(url_for('home'))
    current_question_num = session['current_question']
    
    if request.method == 'POST':
        answer = request.form['answer']
        question_data = questions[current_question_num]
        selected_option = question_data['options'][int(answer)]
        
        for mbti_type,score in selected_option.items():
            if mbti_type != "text":
                session['scores'][mbti_type] += score
        if current_question_num == len(questions) -1:
            return redirect(url_for('result'))
        else:
            session['current_question'] = current_question_num + 1
            return redirect(url_for('test'))
    else:
        question_data = questions[current_question_num]
        return render_template('test.html',question_num = current_question_num + 1,question_data=question_data,total_question_num=len(questions))

@app.route("/result")
def result():
    mbti_result = ""
    mbti_result += "E" if session['scores']['E'] >= session['scores']['I'] else "I"
    mbti_result += "S" if session['scores']['S'] >= session['scores']['N'] else "N"
    mbti_result += "T" if session['scores']['T'] >= session['scores']['F'] else "F"
    mbti_result += "J" if session['scores']['J'] >= session['scores']['P'] else "P"
    desc= mbti_types[mbti_result]
    return render_template('result.html',scores = session['scores'],mbti_result = mbti_result, desc = desc)

if __name__=='__main__':
    app.run(debug = True)