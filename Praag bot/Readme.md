Absoluut\! Hier is de volledige Engelse vertaling van je README, met behoud van alle Markdown-opmaak.  
---

# **Prague Guide Bot 🍻**

This is a personal, multilingual Telegram bot that functions as an interactive guide for the city of Prague. The bot provides recommendations for restaurants, bars, and sights upon request, sorted by category and district.

## **✨ Features**

* **Multilingual Interface**: Supports Dutch and English (expandable).  
* **Main Menu with Buttons**: Easy navigation via a persistent ReplyKeyboard (🍻 Food, 🍸 Drinks, etc.).  
* **Dynamic Categories**: Asks the user to choose a district after selecting a category.  
* **Complete Lists**: Shows all saved tips for a chosen category/district, instead of just a single random one.  
* **Google Maps Integration**: Every location tip includes an "Open on Google Maps" button for direct navigation.  
* **Modular Structure**: Code is neatly split into handlers, data, and configuration for easy maintenance.

## **📁 Project Structure**

The bot is built with a modular structure to keep the logic, data, and configuration separate.

praag-bot/  
│  
├── data/  
│   ├── tips.py           \# The "database" with all locations and tips.  
│   └── translations.py   \# All translations for the bot interface (UI).  
│  
├── handlers/  
│   ├── commands.py       \# Functions for commands (/start, /language) and the main menu buttons.  
│   └── callbacks.py      \# Functions for handling button clicks (language choice, region choice).  
│  
├── utils/  
│   └── translator.py     \# The 'get\_text' helper function for translations.  
│  
├── config.py             \# Stores the secret BOT\_TOKEN.  
├── main.py               \# The entry point of the application. Registers all handlers.  
└── README.md             \# This file.

## **🚀 Setup & Installation**

Follow these steps to run the bot locally.

### **1\. Prerequisites**

* [Python 3.10](https://www.python.org/) or newer  
* A Telegram Bot Token from [@BotFather](https://t.me/botfather)

### **2\. Installation**

1. **Clone or download the project:**  
   Bash  
   git clone \[your-git-repository-url\]  
   cd praag-bot

2. **Create a virtual environment (recommended):**  
   Bash  
   python \-m venv venv  
   source venv/bin/activate  \# On Windows: venv\\Scripts\\activate

3. **Install the required Python library:**  
   Bash  
   pip install python-telegram-bot \--upgrade

### **3\. Configuration**

1. Open the config.py file.  
2. Paste your Telegram Bot Token (which you received from BotFather) into the BOT\_TOKEN variable.  
   Python  
   \# config.py  
   BOT\_TOKEN \= "YOUR\_TELEGRAM\_BOT\_TOKEN\_HERE"

### **4\. Populating Data**

* Open data/tips.py to add your own locations, descriptions, and Google Maps links. Follow the existing multilingual structure.  
* Open data/translations.py to modify any interface texts.

## **▶️ Running the Bot**

Once the configuration and installation are complete, you can start the bot.

1. Make sure your virtual environment is activated.  
2. Run the main.py script:  
   Bash  
   python main.py

3. Your terminal will show Bot is gestart... (or a similar "Bot has started..." message). You can now open your bot on Telegram and chat with it.

## **🤖 Bot Commands**

* /start \- Starts the bot and shows the main menu.  
* /language \- Shows the buttons to set your preferred language (NL/EN).  
* /stop \- Hides the main menu with buttons.

---

