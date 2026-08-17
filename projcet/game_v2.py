"""Игра угадай число
Компьютер сам загадывает и сам угадывает число
"""

import numpy as np


def random_predict(number: int = 1) -> int:
    """Угадываем число методом деления пополам (бинарный поиск)"""
    count = 0
    min_val = 1
    max_val = 100
    
    while True:
        count += 1
        # Берем число ровно посередине текущего диапазона
        predict_number = (min_val + max_val) // 2 
        
        if number == predict_number:
            break  # Угадали! Выходим из цикла.
        elif number > predict_number:
            min_val = predict_number + 1  # Загаданное число больше -> отбрасываем всё, что меньше
        else:
            max_val = predict_number - 1  # Загаданное число меньше -> отбрасываем всё, что больше
            
    return count

def score_game(random_predict) -> int:
    """За какое количство попыток в среднем за 1000 подходов угадывает наш алгоритм

    Args:
        random_predict ([type]): функция угадывания

    Returns:
        int: среднее количество попыток
    """
    count_ls = []
    #np.random.seed(1)  # фиксируем сид для воспроизводимости
    random_array = np.random.randint(1, 101, size=(1000))  # загадали список чисел

    for number in random_array:
        count_ls.append(random_predict(number))

    score = int(np.mean(count_ls))
    print(f"Ваш алгоритм угадывает число в среднем за:{score} попыток")
    return score


if __name__ == "__main__":
    # RUN
    score_game(random_predict)
