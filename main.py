from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = [Question(a["text"], a["answer"]) for a in question_data]

quiz = QuizBrain(question_bank)

while quiz.still_has_questions():
  quiz.next_question()

print("You've completed the quiz\n")
print(f"Your final score is {quiz.score} out of {quiz.question_number}")