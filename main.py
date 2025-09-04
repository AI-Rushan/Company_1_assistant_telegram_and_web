import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from functions import save_application_to_sheets, send_telegram_notification, ask_openai_assistant, validate_application_data, is_question_or_offtopic, is_valid_phone, format_application_notification
from collections import deque, defaultdict
import threading
import openai
import requests
import time
import json

app = Flask(__name__)
# CORS отключен - nginx обрабатывает CORS заголовки
# CORS(app)

# In-memory хранилище истории и thread_id для каждого пользователя
user_threads = {}  # user_id: thread_id
user_histories = defaultdict(lambda: deque(maxlen=30))  # user_id: deque of (role, content)
lock = threading.Lock()

# In-memory хранилище состояния пользователя
user_states = defaultdict(dict)  # user_id: {'mode': ..., 'step': ..., 'data': {...}}

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
OPENAI_ASSISTANT_TOKEN = os.getenv('OPENAI_ASSISTANT_TOKEN')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

# --- Telegram webhook (обновлено) ---
@app.route('/webhook', methods=['POST'])
def telegram_webhook():
    data = request.json
    if 'message' in data:
        user_id = str(data['message']['from']['id'])
        text = data['message'].get('text', '')
        # Обработка команд и кнопок
        if text == '/start':
            send_telegram_buttons(user_id)
            user_states[user_id] = {'mode': None, 'step': None, 'data': {}}
            return jsonify({'ok': True})
        elif text == 'Быстрая запись':
            user_states[user_id] = {'mode': 'fast_record', 'step': 'name', 'data': {}}
            send_telegram_message(user_id, 'Введите ваше имя:')
            return jsonify({'ok': True})
        elif text == 'Консультация':
            user_states[user_id] = {'mode': 'consult', 'step': None, 'data': {}}
            send_telegram_message(user_id, 'Вы в режиме консультации. Задайте ваш вопрос!')
            return jsonify({'ok': True})
        # Пошаговый сбор данных
        state = user_states.get(user_id, {})
        if state.get('mode') == 'fast_record':
            step = state.get('step')
            data = state.get('data', {})
            # Проверка: если пользователь пишет вопрос или не по сценарию — переводим в консультацию
            if is_question_or_offtopic(text):
                # Формируем системное сообщение с уже собранными данными
                context_lines = []
                for k, v in data.items():
                    if v:
                        context_lines.append(f"{k}: {v}")
                context_str = "\n".join(context_lines)
                system_message = (
                    "Пользователь начал процесс быстрой записи и уже ввел следующие данные:\n"
                    f"{context_str}\n"
                    "Далее пользователь задал вопрос (или отклонился от сценария):"
                )
                # Добавляем системное сообщение и сам вопрос в историю ассистента
                with lock:
                    thread_id = user_threads.get(user_id)
                    if not thread_id:
                        thread_id = create_openai_thread()
                        user_threads[user_id] = thread_id
                    # Явно отправляем системное сообщение и вопрос в OpenAI thread
                    openai.api_key = OPENAI_API_KEY
                    openai.beta.threads.messages.create(
                        thread_id=thread_id,
                        role="user",
                        content=system_message
                    )
                    openai.beta.threads.messages.create(
                        thread_id=thread_id,
                        role="user",
                        content=text
                    )
                    user_histories[user_id].append({'role': 'user', 'content': system_message})
                    user_histories[user_id].append({'role': 'user', 'content': text})
                user_states[user_id]['mode'] = 'consult'
                user_states[user_id]['step'] = None
                # data не очищаем!
                response_text = handle_user_message(user_id, text, source='telegram')
                send_telegram_message(user_id, response_text)
                return jsonify({'ok': True})
            if step == 'name':
                data['name'] = text
                user_states[user_id]['step'] = 'phone'
                send_telegram_message(user_id, 'Введите ваш телефон:')
            elif step == 'phone':
                if not is_valid_phone(text):
                    send_telegram_message(user_id, 'Пожалуйста, введите корректный номер телефона (10 или 11 цифр).')
                    return jsonify({'ok': True})
                data['phone'] = text
                user_states[user_id]['step'] = 'service'
                send_telegram_message(user_id, 'Какую услугу вы хотите?')
            elif step == 'service':
                data['service'] = text
                user_states[user_id]['step'] = 'date'
                send_telegram_message(user_id, 'На какую дату хотите записаться?')
            elif step == 'date':
                data['date'] = text
                user_states[user_id]['step'] = 'master'
                send_telegram_message(user_id, 'К какому мастеру хотите записаться?')
            elif step == 'master':
                data['master'] = text
                user_states[user_id]['step'] = 'comment'
                send_telegram_message(user_id, 'Оставьте комментарий (или напишите "-"):')
            elif step == 'comment':
                data['comment'] = text
                # Валидация и сохранение
                valid, msg = validate_application_data(data)
                if not valid:
                    send_telegram_message(user_id, f'Ошибка: {msg}')
                    user_states[user_id]['step'] = 'name'
                    send_telegram_message(user_id, 'Введите ваше имя:')
                else:
                    save_application_to_sheets(data, source='telegram')
                    notif = format_application_notification(data, source='telegram')
                    send_telegram_notification(notif)
                    send_telegram_message(user_id, 'Спасибо! Ваша заявка принята.')
                    user_states[user_id] = {'mode': None, 'step': None, 'data': {}}
            return jsonify({'ok': True})
        # Режим консультации
        elif state.get('mode') == 'consult':
            response_text = handle_user_message(user_id, text, source='telegram')
            send_telegram_message(user_id, response_text)
            return jsonify({'ok': True})
        # По умолчанию — отправить кнопки
        send_telegram_buttons(user_id)
    return jsonify({'ok': True})

# --- Веб-чат для Tilda ---
@app.route('/webchat', methods=['POST'])
def webchat():
    data = request.json
    user_id = str(data.get('user_id', 'web_' + str(int(time.time()*1000))))
    text = data.get('message', '')
    response_text = handle_user_message(user_id, text, source='web')
    # Если в response_text есть спец. маркер (например, "__NEW_BOOKING__"), отправить уведомление
    # (или можно доработать handle_user_message для возврата спец. флага)
    return jsonify({'response': response_text})

# --- Healthcheck ---
@app.route('/health', methods=['GET'])
def health():
    return 'OK', 200

# --- Вспомогательные функции ---
def send_telegram_message(chat_id, text):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    payload = {'chat_id': chat_id, 'text': text}
    requests.post(url, data=payload)

# --- Кнопки для Telegram ---
def send_telegram_buttons(chat_id):
    url = f'https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage'
    keyboard = [["Быстрая запись", "Консультация"]]
    reply_markup = {"keyboard": keyboard, "resize_keyboard": True, "one_time_keyboard": False}
    payload = {'chat_id': chat_id, 'text': 'Выберите пожалуйста действие:', 'reply_markup': json.dumps(reply_markup)}
    requests.post(url, data=payload)

# --- Основная логика обработки сообщений ---
def handle_user_message(user_id, text, source='telegram'):
    with lock:
        thread_id = user_threads.get(user_id)
        history = user_histories[user_id]

    # Если нет thread_id — создаём новый через OpenAI API
    if not thread_id:
        thread_id = create_openai_thread()
        with lock:
            user_threads[user_id] = thread_id

    # Запрос к OpenAI Assistant с thread_id
    response = ask_openai_with_thread(text, thread_id, [], source=source)

    # Добавляем сообщение пользователя и ответ ассистента в локальную историю
    with lock:
        history.append({'role': 'user', 'content': text})
        history.append({'role': 'assistant', 'content': response})

    return response

# --- OpenAI Assistant с поддержкой thread_id ---
def create_openai_thread():
    openai.api_key = OPENAI_API_KEY
    thread = openai.beta.threads.create()
    return thread.id

def ask_openai_with_thread(message, thread_id, messages, source='web'):
    openai.api_key = OPENAI_API_KEY
    # Отправляем новое сообщение в thread
    openai.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=message
    )
    # Запускаем ассистента
    run = openai.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=OPENAI_ASSISTANT_TOKEN
    )
    # Ждем завершения run (polling)
    for _ in range(20):
        run_status = openai.beta.threads.runs.retrieve(thread_id=thread_id, run_id=run.id)
        print(f"DEBUG: Run status: {run_status.status}")
        if run_status.status == 'completed':
            break
        elif run_status.status == 'requires_action':
            print(f"DEBUG: Function calling required!")
            # Обрабатываем Function Calling
            tool_calls = run_status.required_action.submit_tool_outputs.tool_calls
            tool_outputs = []
            
            for tool_call in tool_calls:
                if tool_call.function.name == 'save_booking_data':
                    # Парсим аргументы функции
                    import json
                    args = json.loads(tool_call.function.arguments)
                    
                    # Сохраняем данные в Google Sheets
                    try:
                        print(f"DEBUG: Сохраняем данные: {args}")
                        # Логируем каждое поле отдельно
                        print(f"DEBUG: name={args.get('name')}")
                        print(f"DEBUG: phone={args.get('phone')}")
                        print(f"DEBUG: service={args.get('service')}")
                        print(f"DEBUG: datetime={args.get('datetime')}")
                        print(f"DEBUG: master_category={args.get('master_category')}")
                        print(f"DEBUG: comments={args.get('comments')}")
                        save_application_to_sheets(args, source=source)
                        notif = format_application_notification(args, source=source)
                        send_telegram_notification(notif)
                        print(f"DEBUG: Данные успешно сохранены")
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": "Заявка успешно сохранена в Google Sheets"
                        })
                    except Exception as e:
                        print(f"DEBUG: Ошибка при сохранении: {str(e)}")
                        tool_outputs.append({
                            "tool_call_id": tool_call.id,
                            "output": f"Ошибка при сохранении: {str(e)}"
                        })
            # Отправляем результаты выполнения функций
            openai.beta.threads.runs.submit_tool_outputs(
                thread_id=thread_id,
                run_id=run.id,
                tool_outputs=tool_outputs
            )
        elif run_status.status == 'failed':
            return 'Извините, произошла ошибка при обработке запроса.'
        time.sleep(1)
    # Получаем последнее сообщение ассистента
    messages_resp = openai.beta.threads.messages.list(thread_id=thread_id)
    # Ищем самое последнее сообщение от ассистента
    for msg in messages_resp.data:
        if msg.role == 'assistant':
            return msg.content[0].text.value
    return 'Извините, не удалось получить ответ ассистента.'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5010, debug=True)