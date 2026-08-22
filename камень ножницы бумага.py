import random

def get_user_choice():
    print("Выберите: камень, ножницы или бумага?")
    user_choice = input().lower()
    while user_choice not in ['камень', 'ножницы', 'бумага']:
        print("Некорректный выбор. Попробуйте снова: камень, ножницы или бумага?")
        user_choice = input().lower()
    return user_choice

def get_computer_choice():
    return random.choice(['камень', 'ножницы', 'бумага'])

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return 'Ничья!'
    elif (user_choice == 'камень' and computer_choice == 'ножницы') or \
         (user_choice == 'ножницы' and computer_choice == 'бумага') or \
         (user_choice == 'бумага' and computer_choice == 'камень'):
        return 'Вы победили!'
    else:
        return 'Компьютер победил!'

def rock_paper_scissors():
    print("Добро пожаловать в 'Камень, ножницы, бумага'!")
    
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()

        print(f"Ваш выбор: {user_choice}")
        print(f"Выбор компьютера: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)
        print(result)

        print("Хотите сыграть еще раз? (да/нет)")
        play_again = input().lower()
        if play_again != 'да':
            break

if __name__ == "__main__":
    rock_paper_scissors()