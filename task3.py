class QuestionNode:
    def __init__(self, question, left=None, right=None):
        self.question = question  # Текст вопроса 
        self.left = left          # Ветка "Да"
        self.right = right        # Ветка "Нет"

    def is_leaf(self):
        
        return self.left is None and self.right is None


class AnimalGame:
    def __init__(self):
        self.root = self._build_initial_tree()

    def _build_initial_tree(self):
        # Создаем начальное дерево вручную 
        dog = QuestionNode("Собака")
        cat = QuestionNode("Кошка")
        barks = QuestionNode("Оно лает?", left=dog, right=cat)
        
        fish = QuestionNode("Рыба")
        snake = QuestionNode("Змея")
        breathes_water = QuestionNode("Оно дышит в воде?", left=fish, right=snake)
        
        bird = QuestionNode("Птица")
        has_scales = QuestionNode("Оно покрыто чешуей?", left=breathes_water, right=bird)
        
        
        return QuestionNode("Это млекопитающее?", left=barks, right=has_scales)

    def play(self):
        print("Загадай животное, а я попробую угадать.")
        current_node = self.root

        
        while not current_node.is_leaf():
            answer = input(current_node.question + " (да/нет): ").strip().lower()
            if answer in ["да", "д", "yes", "y"]:
                current_node = current_node.left
            else:
                current_node = current_node.right

    
        guess = current_node.question
        print(f"Я думаю, это {guess}.")
        user_answer = input("Я угадал? (да/нет): ").strip().lower()

        if user_answer in ["да", "д", "yes", "y"]:
            print("Я угадал! Это было легко.")
        else:
            self._learn(current_node)

    def _learn(self, wrong_node):
        
        print("Я сдаюсь. Какое животное ты загадал?")
        new_animal = input().strip()

        print(f"Какой вопрос поможет отличить '{new_animal}' от '{wrong_node.question}'?")
        new_question = input().strip()

        print(f"Для животного '{new_animal}' ответ на этот вопрос — 'да' или 'нет'?")
        answer = input().strip().lower()

        # Создаем узел для нового животного
        new_animal_node = QuestionNode(new_animal)
        # Сохраняем старое животное, которое программа ошибочно предположила
        old_animal_node = QuestionNode(wrong_node.question)

        
        wrong_node.question = new_question
        
        # Расставляем ветки в зависимости от ответа пользователя
        if answer in ["да", "д", "yes", "y"]:
            wrong_node.left = new_animal_node
            wrong_node.right = old_animal_node
        else:
            wrong_node.left = old_animal_node
            wrong_node.right = new_animal_node

        print("Спасибо! Я запомнил. Давай сыграем еще раз?")


if __name__ == "__main__":
    game = AnimalGame()
    
    # Цикл, чтобы можно было играть несколько раз подряд
    while True:
        game.play()
        again = input("Хочешь сыграть еще раз? (да/нет): ").strip().lower()
        if again not in ["да", "д", "yes", "y"]:
            print("Спасибо за игру! Пока.")
            break