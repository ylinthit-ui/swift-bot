import os
import telebot
from groq import Groq

# 1. Get the keys from the server settings
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN')
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')

# 2. Initialize the Telegram Bot and Groq Client
bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = Groq(api_key=GROQ_API_KEY)

print("SwiftLLMBot is starting up...")

# 3. This handles any incoming text messages
@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        # Send a typing indicator so the user knows the AI is thinking
        bot.send_chat_action(message.chat.id, 'typing')
        
        # Send the user's text to Groq (Llama 3)
        completion = client.chat.completions.create(
            model="llama3-8b-8192",
            messages=[
                {"role": "system", "content": "You are SwiftLLMBot, a helpful, ultra-fast AI assistant on Telegram."},
                {"role": "user", "content": message.text}
            ],
        )
        
        # Get the AI's response text
        bot_response = completion.choices[0].message.content
        
        # Reply back to the user on Telegram
        bot.reply_to(message, bot_response)
        
    except Exception as e:
        print(f"Error: {e}")
        bot.reply_to(message, "Oops! My system glitched. Try again in a second.")

# 4. Keep the bot looking for messages constantly
if name == "main":
    bot.infinity_polling()
