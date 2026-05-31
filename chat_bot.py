from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

bot = ChatBot("Bot")
trainer = ListTrainer(bot)
trainer.train(open("chats.txt").read().splitlines())

while True:
    msg = input("You: ")
    print("Bot:", bot.get_response(msg))