from random import randint
import requests
import random


class Pokemon:
    pokemons = {}

    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer

        self.pokemon_number = randint(1, 1000)
        self.img = self.get_img()
        self.name = self.get_name()
        # self.dmg = self.stats_damage()
        # self.htl = self.stats_health()
        # self.ably = self.get_abilities()
        # self.lvl = 1
        self.hp = random.randint(1000, 500000)
        self.power = random.randint(1000, 500000)
        Pokemon.pokemons[pokemon_trainer] = self

    # Метод для получения картинки покемона через API
    def get_img(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["sprites"]["other"]["official-artwork"]["front_default"]
        else:
            return "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png"

    # Метод для получения имени покемона через API
    def get_name(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["forms"][0]["name"]
        else:
            return "Pikachu"

    # Метод класса для получения информации
    def info(self):
        return (
            f"Имя твоего покеомона: {self.name}\nhealth: {self.hp}\npower: {self.power}"
        )

    # Метод класса для получения картинки покемона
    def show_img(self):
        return self.img

    def attack(self, enemy):

        if isinstance(
            enemy, Wizard
        ):  # Проверка на то, что enemy является типом данных Wizard (является экземпляром класса Волшебник)
            chance = random.randint(1, 5)
            if chance == 1:
                return "Покемон-волшебник применил щит в сражении"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        else:
            enemy.hp = 0
            return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}! "


class Wizard(Pokemon):
    def attack(self, enemy):
        return super().attack(enemy)


class Fighter(Pokemon):
    def attack(self, enemy):
        super_power = random.randint(5, 15)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return result + f"\nБоец применил супер-атаку силой:{super_power} "


if __name__ == "__main__":
    wizard = Wizard("username1")
    fighter = Fighter("username2")

    print(wizard.info())
    print()
    print(fighter.info())
    print()
    print(fighter.attack(wizard))


"""    def stats_health(self):
        health = random.randint(30,150)
        self.health = health 
        return self.health

    def stats_damage(self):
        damage = random.randint(10,29)
        self.damage = damage
        return self.damage

    def get_abilities(self):
        abilities = []
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            for ability_info in data['abilities']:
                ability = ability_info['ability']['name']
                abilities.append(ability)
        return abilities
    
    def level(self):
        return self.lvl

            """
