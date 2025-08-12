#PLEASE NOTICE MATH OPERATIONS MUST BE WRITTEN WITH SPACES ex: 5 + 3 NOT 5+3
import json
from difflib import get_close_matches

def load_knowledge_base(file_path: str) -> dict:
    with open(file_path, 'r') as file:
        data: dict = json.load(file)
    return data


def save_knowledge_base(file_path:str , data:dict):
    with open(file_path, 'w') as file:
        json.dump(data, file, indent=2)


def find_best_match(user_question:str, questions: list[str])->str| None:
    matches: list = get_close_matches(user_question, questions, n=1, cutoff=0.6)
    return matches[0] if matches else None


def get_answer_for_question(question: str , knowledge_base: dict) ->str | None:
    for q in knowledge_base["questions"]:
        if q["question"] == question:
            return q["answer"]

def calculate(user_input: str):
    user_input = user_input.replace(" ", "")  # remove spaces
    operator_index = None
    operator = None

    # find operator position
    for idx, ch in enumerate(user_input):
        if ch in "+-*/":
            operator_index = idx
            operator = ch
            break

    if operator_index is None:
        print("No operator found")
        return

    # split numbers
    try:
        num1 = int(user_input[:operator_index])
        num2 = int(user_input[operator_index + 1:])
    except ValueError:
        print("Invalid numbers")
        return

    # perform operation
    match operator:
        case '+':
            print(num1 + num2)
        case '-':
            print(num1 - num2)
        case '*':
            print(num1 * num2)
        case '/':
            if num2 != 0:
                print(num1 / num2)
            else:
                print("Error: Division by zero")
   




    


def chat_bot():
    knowledge_base: dict = load_knowledge_base('knowledge_base.json')

    while True:
        stop_all= False
        user_input: str = input("You: ")
        if user_input.lower() == 'quit':
            break
        
        if any(op in user_input for op in "+-/*"):
            calculate(user_input)
            continue



        best_match: str | None = find_best_match(user_input, [q["question"]for q in knowledge_base["questions"]] )

        if best_match:
            answer: str = get_answer_for_question(best_match, knowledge_base)
            print(f'Bot: {answer}')

        else:
            print("Bot: I don\'t know the answer. Can you teach me?")
            new_answer: str = input('type answer or "skip" to skip: ')

            if new_answer.lower() != 'skip':
                knowledge_base["questions"].append({"question": user_input, "answer": new_answer})
                save_knowledge_base('knowledge_base.json', knowledge_base)
                print('Bot: Thank you! I learned a new response')

        
if __name__=='__main__':
    chat_bot()