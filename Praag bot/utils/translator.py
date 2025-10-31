
from data.translations import translations

def get_text(key: str, context, **kwargs) -> str:

    language_code = context.user_data.get('language', 'nl')
    
    text_template = translations.get(language_code, {}).get(key, f"_{key}_")
    return text_template.format(**kwargs)