from random import shuffle
from random import randint
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import(QApplication, QWidget, QLabel, QPushButton, QRadioButton, QVBoxLayout, QGroupBox, QButtonGroup, QHBoxLayout)

question_list=[]

app=QApplication([])
window=QWidget()
window.setWindowTitle('Memory Card')
window.resize(400, 300)

lbquestion=QLabel('Какой национальности не существует?')

btn_answer=QPushButton('Ответить')

RadioGroupBox=QGroupBox('Варианты ответов')
rbtn1=QRadioButton('Эскимосы')
rbtn2=QRadioButton('Смурфы')
rbtn3=QRadioButton('Японцы')
rbtn4=QRadioButton('Французы')

RadioGroup=QButtonGroup()
RadioGroup.addButton(rbtn1)
RadioGroup.addButton(rbtn2)
RadioGroup.addButton(rbtn3)
RadioGroup.addButton(rbtn4)

layout_ans1=QHBoxLayout()
layout_ans2=QVBoxLayout()
layout_ans3=QVBoxLayout()

layout_ans2.addWidget(rbtn1)
layout_ans2.addWidget(rbtn2)
layout_ans3.addWidget(rbtn3)
layout_ans3.addWidget(rbtn4)
layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)

RadioGroupBox.setLayout(layout_ans1)

layout_quest=QHBoxLayout()
layout_quest.addWidget(lbquestion)
layout_rb=QHBoxLayout()
layout_rb.addWidget(RadioGroupBox)
layout_ans=QHBoxLayout()
layout_ans.addWidget(btn_answer)

main_layout=QVBoxLayout()
main_layout.addLayout(layout_quest)
main_layout.addLayout(layout_rb)
main_layout.addLayout(layout_ans)

window.setLayout(main_layout)

result=QGroupBox('Результат теста')
res1=QLabel('Правильно/Неправильно')
res2=QLabel('Правильный ответ')
layout_result=QVBoxLayout()
layout_result.addWidget(res1)
layout_result.addWidget(res2)
result.setLayout(layout_result)
layout_rb.addWidget(result)

asks=[rbtn1, rbtn2, rbtn3, rbtn4]
result.hide()
def show_question():
    result.hide()
    RadioGroupBox.show()
    btn_answer.setText('Ответить')
    RadioGroup.setExclusive(False)
    rbtn1.setChecked(False)
    rbtn2.setChecked(False)
    rbtn3.setChecked(False)
    rbtn4.setChecked(False)
    RadioGroup.setExclusive(True)

def show_result():
    RadioGroupBox.hide()
    result.show()
    btn_answer.setText('Следующий вопрос')
    

def check_answer():
    if asks[0].isChecked():
        show_correct('Правильно')
        window.score+=1
        rating=window.score/window.total*100
        print('Статистика\n-Всего вопросов', window.total)
        print('\n-Правильных ответов:', window.score)
        print('Результат', rating, '%')
    else:
        show_correct('Неверно')
        rating=window.score/window.total*100
        print('Результат', rating, '%')

def show_correct(res):
    res1.setText(res)
    show_result()

def next_question():
    window.total+=1
    print('Статистика\n-Всего вопросов', window.total)
    print('\n-Правильных ответов:', window.score)
    cur_question=randint(0, len(question_list)-1)
    q=question_list[cur_question]
    ask(q)

class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question=question
        self.right_answer=right_answer
        self.wrong1=wrong1
        self.wrong2=wrong2
        self.wrong3=wrong3

def ask(q: Question):
    shuffle(asks)
    asks[0].setText(q.right_answer)
    asks[1].setText(q.wrong1)
    asks[2].setText(q.wrong2)
    asks[3].setText(q.wrong3)
    lbquestion.setText(q.question)
    res2.setText(q.right_answer)
    show_question()
def click_ok():
    if btn_answer.text()=='Ответить':
        check_answer()
    else:
        next_question()

question_list.append(
    Question('Как называется самая высокая гора в мире?','Эверест', 'Килиманджаро', 'Эльбрус', 'Мак-Кинли'
))
question_list.append(
    Question('В каком году произошла Октябрьская революция?', '1917', '1905', '1918', '1922'
))
question_list.append(
    Question('Какой химический элемент является самым легким?', 'Водород', 'Кислород', 'Азот', 'Гелий'
))
question_list.append(
    Question('Кто написал картину Звездная ночь?', 'Винсент Ван Гог', 'Пабло Пикассо', 'Клод Моне', 'Сальвадор Дали'
))
question_list.append(
    Question('Сколько дней в високосном году?', '366', '364', '365', '367'
))
question_list.append(
    Question('Первая буква алфавита','А', 'B', 'Б', 'Г'
    )
)
question_list.append(Question(
    'Какой сейчас год?', '2026', '2024','1992', '2030')

)

btn_answer.clicked.connect(click_ok)
window.total=0
window.score=0
next_question()  
window.show()
app.exec_()

    
#создай приложение для запоминания информации