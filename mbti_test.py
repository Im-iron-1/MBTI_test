from flask import * # 파이선 라이브러리 불러오기(flask 전부)
from questions import questions
from mbti_type import mbti_type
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
        session['current_question'] = current_question_num + 1
        return redirect(url_for('test'))
    else:
        question_data = questions[current_question_num]
        return render_template('test.html',question_num = current_question_num + 1,question_data=question_data,total_question_num=len(questions))

@app.route("/result")
def result():
    mbti_result = "ESTJ"
    desc= mbti_type[mbti_result]
    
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
    return render_template('result.html',scores = scores,mbti_result = mbti_result, mbti_desc = desc)

if __name__=='__main__':
    app.run(debug = True)   
    
# mbti 16개 설명
# 코드 

#분석가형 (Analysts)
#INTJ (전략가): 독립적, 전략적, 통찰력, 장기적 목표 중시, 때로 비현실적.
#INTP (논리학자): 지적 호기심, 창의적, 논리적, 복잡한 문제 해결, 현실 감각 부족 가능성.
#NTJ (통솔자): 카리스마, 효율성 추구, 단호함, 비효율적인 것 싫어함.
#ENTP (변론가): 논쟁적, 아이디어 풍부, 유연함, 논리적 토론 즐김, 현실 감각 부족 가능성. 
#외교관형 (Diplomats)
#INFJ (옹호자): 통찰력, 이상주의, 공감, 조화 중시, 갈등 회피.
#INFP (활동가): 이상 추구, 공감 능력, 창의적, 타인에게 헌신적, 현실적 문제 놓칠 수 있음.
#ENFJ (선도자): 카리스마, 타인 관심, 리더십, 평화 중시, 타인 감정에 과몰입 가능성.
#ENFP (활동가): 열정적, 호기심 많음, 사교적, 새로운 경험 추구, 계획 미루기 쉬움. 
#현실주의자형 (Sentinels)
#ISTJ (청렴결백): 성실, 책임감, 체계적, 현실적, 규칙 준수.
#ISFJ (수호자): 헌신적, 협력적, 친절, 책임감, 조용하지만 단호함.
#ESTJ (경영자): 현실적, 조직적, 효율성 중시, 지도력, 때로 독단적일 수 있음.
#ESFJ (집정관): 사교적, 공감, 봉사, 조화 중시, 타인 기분 맞추려 과도한 희생 가능. 
#탐험가형 (Explorers)
#ISTP (만능재주꾼): 관찰력, 논리적, 문제 해결, 실용적, 규칙과 통념 싫어함.
#ISFP (모험가): 예술적, 조용함, 따뜻함, 현실 적응력, 갈등 시 소극적.
#ESTP (사업가): 즉흥적, 활기참, 현실적, 행동파, 계획 세우는 것 싫어함.
#ESFP (연예인): 낙천적, 즉흥적, 사교적, 현재 즐김, 주의 산만할 수 있음. 