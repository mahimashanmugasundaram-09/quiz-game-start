class QuizBrain:
    def __init__(self,q_list):
        self.questionnumber=0
        self.score=0
        self.question_list=q_list
    def still_has_questions(self):
        return self.questionnumber<len(self.question_list)


    def next_question(self):
        current_question=self.question_list[self.questionnumber]
        self.questionnumber+=1
        user_answer=input(f"Q.{self.questionnumber}:{current_question.text}(True/False):")
        self.check_answer(user_answer,current_question.answer)
    def check_answer(self,user_answer,correct_answer):
        if user_answer.lower()==correct_answer.lower():
            self.score+=1
            print("you got it right!!")
        else:
            print("that's wrong")
        print(f"the correct answer:{correct_answer}")
        print(f"your current score is :{self.score}/{self.questionnumber}")





