# handlers/callbacks.py

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from telegram.constants import ParseMode
from data.tips import PRAAG_TIPS
from utils.translator import get_text

async def set_language(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Slaat de gekozen taal op en geeft een bevestiging."""
    query = update.callback_query
    await query.answer()
    lang_code = query.data.split('_')[1]
    context.user_data['language'] = lang_code
    await query.edit_message_text(text=get_text('language_selected', context))

async def regio_keuze_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()
    categorie, regio = query.data.split('_', 1)

    lang_code = context.user_data.get('language', 'nl')

    gefilterde_lijst = [
        tip for tip in PRAAG_TIPS
        if tip['categorie'] == categorie and 'regio' in tip and tip['regio'] == regio
    ]


    await query.edit_message_text(
        text=get_text('tips_found', context, aantal=len(gefilterde_lijst), categorie=categorie, regio=regio)
    )

    for tip in gefilterde_lijst:
        naam_vertaald = tip['naam'].get(lang_code, tip['naam'].get('nl', 'Naam niet beschikbaar'))
        beschrijving_vertaald = tip['beschrijving'].get(lang_code, tip['beschrijving'].get('nl', 'Beschrijving niet beschikbaar'))

        bericht_per_tip = f"<b>📍 {naam_vertaald}</b>\n"
        bericht_per_tip += f"{beschrijving_vertaald}\n\n"
        
        if tip.get('adres'):
            bericht_per_tip += f"<i>{get_text('label_address', context)}: {tip['adres']}</i>\n"
        if tip.get('telefoon'):
            bericht_per_tip += f"<i>📞 {get_text('label_phone', context)}: {tip['telefoon']}</i>\n"

        reply_markup = None
        if tip.get('maps_link'):
            keyboard = [[InlineKeyboardButton(
                get_text('button_maps', context), 
                url=tip.get('maps_link')
            )]]
            reply_markup = InlineKeyboardMarkup(keyboard)

        await context.bot.send_message(
            chat_id=query.message.chat_id,
            text=bericht_per_tip,
            parse_mode=ParseMode.HTML,
            reply_markup=reply_markup
        )