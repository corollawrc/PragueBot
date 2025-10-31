# handlers/commands.py

import random
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ContextTypes
from telegram.constants import ParseMode

from data.tips import PRAAG_TIPS
from utils.translator import get_text 

async def handle_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    incoming_text = update.message.text

    if incoming_text == get_text('button_eat', context):
        await eten(update, context)
    elif incoming_text == get_text('button_drink', context):
        await drinken(update, context)
    elif incoming_text == get_text('button_see', context):
        await zien(update, context)
    elif incoming_text == get_text('button_tip', context):
        await tip(update, context)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    main_menu_keyboard = [
        [get_text('button_eat', context), get_text('button_drink', context)],
        [get_text('button_see', context), get_text('button_tip', context)]
    ]
    reply_markup = ReplyKeyboardMarkup(main_menu_keyboard, resize_keyboard=True)
    
    await update.message.reply_text(
        get_text('welcome', context), 
        reply_markup=reply_markup
    )

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Verbergt het hoofdmenu."""
    await update.message.reply_text(
        get_text('menu_hidden', context), 
        reply_markup=ReplyKeyboardRemove()
    )

async def toon_regio_knoppen(update: Update, context: ContextTypes.DEFAULT_TYPE, categorie: str):
    unieke_regios = set(tip['regio'] for tip in PRAAG_TIPS if 'regio' in tip and tip['categorie'] == categorie)
    
    if not unieke_regios:
        await update.message.reply_text(get_text('no_locations_in_category', context, categorie=categorie))
        return

    keyboard = []
    for regio in sorted(list(unieke_regios)):
        callback_data = f"{categorie}_{regio}"
        keyboard.append([InlineKeyboardButton(regio, callback_data=callback_data)])
        
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        get_text('choose_district', context, categorie=categorie), 
        reply_markup=reply_markup
    )

async def language(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    keyboard = [
        [InlineKeyboardButton("Nederlands 🇳🇱", callback_data="setlang_nl")],
        [InlineKeyboardButton("English 🇬🇧", callback_data="setlang_en")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        get_text('language_select', context), 
        reply_markup=reply_markup
    )


async def eten(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await toon_regio_knoppen(update, context, 'eten')

async def drinken(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await toon_regio_knoppen(update, context, 'drinken')

async def zien(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await toon_regio_knoppen(update, context, 'zien')

async def tip(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Zoekt alle algemene tips en stuurt ze als aparte berichten."""
    algemene_tips = [t for t in PRAAG_TIPS if t['categorie'] == 'tip']
    
    if not algemene_tips:
        await update.message.reply_text(get_text('no_general_tips', context))
        return

    aantal = len(algemene_tips)
    await update.message.reply_text(get_text('general_tips_found', context, aantal=aantal))

    for tip_item in algemene_tips:
        bericht = f"<b>💡 {tip_item['naam']}</b>\n\n"
        bericht += f"{tip_item.get('beschrijving', 'Geen beschrijving beschikbaar.')}"
        await update.message.reply_text(text=bericht, parse_mode=ParseMode.HTML)