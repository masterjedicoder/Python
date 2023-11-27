import os
import sys
sys.path.insert(1, os.path.join(os.path.expanduser('~'), 'Desktop/Python/PracticePackages/TextStyler'))
from TextStyler import TextStyler
import random

questions = [
	{
		'question': 'What is the capital of the United States?',
		'choices': ['New York', 'Washington D.C.', 'Los Angeles', 'Chicago'],
		'answer': 'washington d.c.'
	},
	{
		'question': 'Who is the author of “Harry Potter”?',
		'choices': ['J.K. Rowling', 'Stephen King', 'Agatha Christie', 'George R.R. Martin'],
		'answer': 'j.k. rowling'
	},
	{
		'question': 'What is the chemical symbol for water?',
		'choices': ['H2O2', 'CO2', 'NaCl', 'H2O'],
		'answer': 'h2o'
	},
	{
		'question': 'Who painted the “Mona Lisa”?',
		'choices': ['Vincent van Gogh', 'Pablo Picasso', 'Michelangelo', 'Leonardo da Vinci'],
		'answer': 'leonardo da vinci'
	},
	{
		'question': 'What is the largest planet in our solar system?',
		'choices': ['Earth', 'Mars', 'Saturn', 'Jupiter'],
		'answer': 'jupiter'
	},
	{
		'question': 'Who won the Nobel Prize in Physics in 2020?',
		'choices': ['Einstein, Bohr and Schrödinger', 'Curie, Rutherford and Thomson', 'Planck, Heisenberg and Dirac', 'Penrose, Genzel and Ghez'],
		'answer': 'penrose, genzel and ghez'
	},
	{
		'question': 'What is the capital of Bhutan?',
		'choices': ['Kathmandu', 'Dhaka', 'New Delhi', 'Thimphu'],
		'answer': 'thimphu'
	},
	{
		'question': 'Who is known as the “Father of Computer Science”?',
		'choices': ['Bill Gates', 'Steve Jobs', 'Charles Babbage', 'Alan Turing'],
		'answer': 'alan turing'
	},
	{
		'question': 'What is the deepest point in the ocean?',
		'choices': ['28,20′', '32,10′', '34,30′', '36,20′'],
		'answer': '36,20′'
	},
	{
		'question': 'Who is the author of “The Disastrous Life of Saiki K.”?',
		'choices': ['Eiichiro Oda', 'Akira Toriyama', 'Masashi Kishimoto', 'Shuichi Aso'],
		'answer': 'shuichi aso'
	},
	{
		'question': 'How many volumes does “The Disastrous Life of Saiki K.” manga have?',
		'choices': ['20', '15', '30', '26'],
		'answer': '26'
	},
	{
		'question': 'What is the name of the first book ever printed using movable type?',
		'choices': ['The Odyssey', 'War and Peace', 'Pride and Prejudice', 'Gutenberg Bible'],
		'answer': 'gutenberg bible'
	},
	{
		'question': 'Can you name a mammal species that lay eggs?',
		'choices': ['Kangaroo', 'Elephant', 'Lion', 'Platypus'],
		'answer': 'platypus'
	},
	{
		'question': 'What is the rarest blood type in humans?',
		'choices': ['A+', 'O+', 'B-', 'AB-'],
		'answer': 'ab-'
	},
	{
		'question': 'What is the name of the largest desert in the world?',
		'choices': ['Sahara Desert', 'Gobi Desert', 'Kalahari Desert', 'Antarctic Desert'],
		'answer': 'antarctic desert'
	},
	{
		'question': 'Can you name a programming language that was developed in the 1970s and is still widely used today?',
		'choices': ['Python', 'Java', 'JavaScript', 'C'],
		'answer': 'c'
	}
]


def get_and_shuffle_question():
    selected_question = random.choice(questions)
    random.shuffle(selected_question['choices'])
    return selected_question

def display_question(selected_question):
    print('Question: ', selected_question['question'])
    for i, choice in enumerate(selected_question['choices']):
        print(f'{i+1}. {choice}')

def get_user_answer():
    user_answer = input("Your answer: ")
    return user_answer

def check_answer(user_answer, selected_question):
    if user_answer.lower() == selected_question['answer']:
        print("Correct!")
        return True
    else:
        print("Incorrect. The correct answer is ", selected_question['answer'])
        return False

def main():
    score = 0
    for _ in range(len(questions)):
        selected_question = get_and_shuffle_question()
        display_question(selected_question)
        attempts = 0
        while attempts < 3:
            user_answer = get_user_answer()
            if user_answer in [str(i+1) for i in range(len(selected_question['choices']))]:
                if check_answer(selected_question['choices'][int(user_answer)-1], selected_question):
                    score += 1
                break
            else:
                attempts += 1
                print("Invalid input. Please enter a number corresponding to the choices.")
        print("Your current score is: ", score)

    print("Your final score is: ", score)
    if score == len(questions):
        print("Congratulations! You're a trivia master!")
    elif score > len(questions) // 2:
        print("Good job! You've got more than half correct!")
    else:
        print("Keep trying! You'll get better!")

if __name__ == '__main__':
    main()