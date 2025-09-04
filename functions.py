import os
import json
import requests
import openai
import pytz
from dotenv import load_dotenv
from google.oauth2.service_account import Credentials
from googleapiclient.discovery import build
import re

# Загрузка переменных окружения
load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
SERVICE_CHAT_ID = os.getenv('SERVICE_CHAT_ID')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_ASSISTANT_TOKEN = os.getenv('OPENAI_ASSISTANT_TOKEN')
GOOGLE_SHEET_ID = os.getenv('GOOGLE_SHEET_ID')

# Инициализация Google Sheets API
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
CREDENTIALS_FILE = 'credentials.json'

def init_google_sheets():
    creds = Credentials.from_service_account_file(CREDENTIALS_FILE, scopes=SCOPES)
    service = build('sheets', 'v4', credentials=creds)
    sheet = service.spreadsheets()
    return sheet

# Сохранение заявки в Google Sheets
def save_application_to_sheets(data: dict, status: str = 'новая', source: str = 'web'):
    sheet = init_google_sheets()
    values = [[
        data.get('name', ''),
        data.get('phone', ''),
        data.get('service', ''),
        data.get('datetime', data.get('date', '')),  # поддерживаем оба варианта
        data.get('master_category', data.get('master', '')),  # поддерживаем оба варианта
        data.get('comments', data.get('comment', '')),  # поддерживаем оба варианта
        status,
        'Telegram' if source == 'telegram' else 'Веб-чат'
    ]]
    body = {'values': values}
    result = sheet.values().append(
        spreadsheetId=GOOGLE_SHEET_ID,
        range='A1',
        valueInputOption='USER_ENTERED',
        body=body
    ).execute()
    return result

# Отправка уведомления в служебный Telegram-чат
def send_telegram_notification(text: str):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    payload = {'chat_id': SERVICE_CHAT_ID, 'text': text, 'parse_mode': 'HTML'}
    response = requests.post(url, data=payload)
    return response.json()

# Взаимодействие с OpenAI Assistant (с отдельным промптом)
def ask_openai_assistant(message: str, context: dict = None):
    openai.api_key = OPENAI_API_KEY
    prompt = f"""
    Ты — умный ассистент салона красоты. Отвечай вежливо, понятно и по делу. Если вопрос о записи — предложи записаться через бота. Если вопрос о ценах или услугах — дай актуальную информацию.
    Вопрос пользователя: {message}
    """
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "system", "content": prompt}, {"role": "user", "content": message}]
    )
    return response.choices[0].message['content']

# Валидация данных заявки
def validate_application_data(data: dict):
    required_fields = ['name', 'phone', 'service', 'date', 'master']
    for field in required_fields:
        if not data.get(field):
            return False, f"Не заполнено поле: {field}"
    # Можно добавить доп. проверки (например, формат телефона)
    return True, "OK"

# --- Управление состоянием пользователя (для Telegram) ---
# user_states хранится в main.py, здесь можно добавить вспомогательные функции при необходимости
# Например, для сброса состояния, проверки режима и т.д.

def reset_user_state(user_states, user_id):
    user_states[user_id] = {'mode': None, 'step': None, 'data': {}}

def is_question_or_offtopic(text: str) -> bool:
    """Определяет, похож ли текст на вопрос или не по сценарию для быстрой записи."""
    text = text.lower().strip()
    question_words = [
        '?', 'сколько', 'как', 'можно ли', 'что если', 'зачем', 'почему', 'где', 'когда', 'какой', 'какая', 'какие', 'кто', 'куда', 'откуда', 'зачем', 'для чего', 'есть ли', 'будет ли', 'можете ли', 'расскажите', 'подскажите', 'объясните', 'помогите', 'интересует', 'хочу узнать', 'расскажите', 'подробнее', 'что такое', 'что входит', 'что делать', 'что будет', 'что значит', 'что посоветуете', 'что лучше', 'что выбрать', 'что рекомендуете', 'что посоветуете', 'что нужно', 'что требуется', 'что необходимо', 'что делать если', 'что делать, если'
    ]
    for word in question_words:
        if word in text:
            return True
    return False

def is_valid_phone(phone: str) -> bool:
    """Проверяет, что телефон содержит 10 или 11 цифр (любые разделители игнорируются)."""
    digits = re.sub(r'\D', '', phone)
    return len(digits) == 10 or len(digits) == 11

def format_application_notification(data: dict, source: str = "web", status: str = "новая") -> str:
    """Форматирует уведомление о заявке для Telegram-канала с эмодзи и источником."""
    source_label = "🟦 Telegram" if source == "telegram" else "🌐 Веб-чат"
    return (
        f"✅ <b>Новая заявка</b> ({source_label})\n"
        f"👤 <b>Имя:</b> {data.get('name', '-') }\n"
        f"📞 <b>Телефон:</b> {data.get('phone', '-') }\n"
        f"💇 <b>Услуга:</b> {data.get('service', '-') }\n"
        f"🗓️ <b>Дата и время:</b> {data.get('datetime', data.get('date', '-') )}\n"
        f"🎓 <b>Мастер:</b> {data.get('master_category', data.get('master', '-') )}\n"
        f"💬 <b>Комментарий:</b> {data.get('comments', data.get('comment', '-') )}\n"
        f"🔖 <b>Статус:</b> {status}"
    )

# Здесь будут другие вспомогательные функции по мере необходимости