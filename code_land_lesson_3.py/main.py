import telebot 
from config import token

from logic import Pokemon

bot = telebot.TeleBot(token) 

@bot.message_handler(commands=['go'])
def go(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        pokemon = Pokemon(message.from_user.username)
        bot.send_photo(message.chat.id, pokemon.show_img())
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_message(message.chat.id,f'your pokemons damage: {pokemon.stats_damage()}')
        bot.send_message(message.chat.id,f'your pokemons health: {pokemon.stats_health()}' )
        bot.send_message(message.chat.id,f'abilities: {pokemon.get_abilities()}')
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


bot.infinity_polling(none_stop=True)

