from qrcode import QRCode
import pytest


class Gamer:
    def __init__(self, name, age, nickname, email):
        self.name = name
        self.age = age 
        self.nickname = nickname
        self.email = email

    def gamer_info(self):
        return (f'gamers name: {self.name}\ngamers nickname: {self.nickname}\ngamers age: {self.age}\ngamers email: {self.email}')    

    def introduce(self):
        return (f"hello my name is {self.name} and i am {self.age} years old")

gamer = Gamer("steve",26,"i_am_steve","steve_2304@email.com")

print('_'*88)
print(gamer.gamer_info())
print('_'*88)





def test_Задание_1_проверка_имени_и_возраста():
    gamer = Gamer("Иван", 14, "John", "john@gmail.com")
    assert hasattr(gamer, 'name'), "Задание 1 не выполнено. Класс 'Gamer' не содержит атрибут 'name'"
    assert hasattr(gamer, 'age'), "Задание 1 не выполнено. Класс 'Gamer' не содержит атрибут 'age'"


def test_Задание_2_добавить_nickname():
    gamer = Gamer("Иван", 14, "John", "john@gmail.com")
    assert hasattr(gamer, 'nickname'), "Задание 2 не выполнено. Класс 'Gamer' не содержит атрибут 'nickname'"


def test_Задание_3_добавить_email():
    gamer = Gamer("Иван", 14, "John", "john@gmail.com")
    assert hasattr(gamer, 'email'), "Задание 3 не выполнено. Класс 'Gamer' не содержит атрибут 'email'"


def test_Задание_4_изменить_сообщение(capsys):
    gamer = Gamer("Иван", 14, "John", "john@gmail.com")
    gamer.introduce()
    captured = capsys.readouterr()
    expected_output = "Привет, меня зовут Иван, мне 14 лет. Всегда на связи по john@gmail.com. Ищи меня в игре по нику John"
    assert expected_output in captured.out, f"Задание 4 не выполнено. Ожидаемое сообщение: {expected_output}, Фактическое: {captured.out}"


if __name__ == "__main__":
    pytest.main(["-v"])