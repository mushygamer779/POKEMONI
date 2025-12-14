import telebot
from config import token
from logic import Wizard
from logic import Fighter
from logic import Pokemon
import random


bot = telebot.TeleBot(token)

"""@bot.message_handler(commands=['go'])
def go(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        pokemon = Pokemon(message.from_user.username)
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, pokemon.info())
      #  bot.send_message(message.chat.id,f'your pokemons damage: {pokemon.stats_damage()}')
     #   bot.send_message(message.chat.id,f'your pokemons health: {pokemon.stats_health()}' )
       # bot.send_message(message.chat.id,f'abilities: {pokemon.get_abilities()}')
       # bot.send_message(message.chat.id,f"level of your pokemon: {pokemon.level()}")
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")"""


@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я бот для игры в покемонов, скорее попробуй создать себе покемона, нажимай - /go",
    )


@bot.message_handler(commands=["go"])
def start(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        chance = random.randint(1, 3)
        if chance == 1:
            pokemon = Pokemon(message.from_user.username)
        elif chance == 2:
            pokemon = Wizard(message.from_user.username)
        elif chance == 3:
            pokemon = Fighter(message.from_user.username)
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, pokemon.info())
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


@bot.message_handler(commands=["attack"])
def attack_pok(message):
    if message.reply_to_message:
        if (
            message.reply_to_message.from_user.username in Pokemon.pokemons.keys()
            and message.from_user.username in Pokemon.pokemons.keys()
        ):
            enemy = Pokemon.pokemons[message.reply_to_message.from_user.username]
            pok = Pokemon.pokemons[message.from_user.username]
            res = pok.attack(enemy)
            bot.send_message(message.chat.id, res)
        else:
            bot.send_message(message.chat.id, "Сражаться можно только с покемонами")
    else:
        bot.send_message(
            message.chat.id,
            "Чтобы атаковать, нужно ответить на сообщения того, кого хочешь атаковать",
        )


@bot.message_handler(commands=["info"])
def poki_info(message):
    if message.from_user.username in Pokemon.pokemons.keys():
        pokki = Pokemon.pokemons[message.from_user.username]
        bot.send_photo(message.chat.id, pokki.get_img())
        bot.send_message(message.chat.id, pokki.info())
    else:
        bot.send_message(
            message.chat.id,
            "you must create your pokemon use the following command /go",
        )


@bot.message_handler(commands=["feed"])
def feed_pok(message):
    if message.from_user.username in Pokemon.pokemons.keys():
        pok = Pokemon.pokemons[message.from_user.username]
        response = pok.feed()
        bot.send_message(message.chat.id, response)
    else:
        bot.send_message(message.chat.id, "У вас нет покемона!")


bot.delete_my_commands(scope=None, language_code=None)

bot.set_my_commands(
    commands=[
        telebot.types.BotCommand("/start", "intro"),
        telebot.types.BotCommand("/go", "random pokemon"),
        telebot.types.BotCommand("/attack", "attack pokemons"),
        telebot.types.BotCommand("/info", "informations about your pokemon"),
    ],
    # scope=telebot.types.BotCommandScopeChat(12345678)  # use for personal command for users
    # scope=telebot.types.BotCommandScopeAllPrivateChats()  # use for all private chats
)

# check command
cmd = bot.get_my_commands(scope=None, language_code=None)
print([c.to_json() for c in cmd])


bot.infinity_polling(none_stop=True)
