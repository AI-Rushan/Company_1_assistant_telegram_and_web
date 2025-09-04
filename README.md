# Company1 Beauty Salon AI Assistant

**Company1 Assistant** — это интеллектуальная система для салона красоты, которая автоматизирует запись клиентов, обработку заявок и коммуникацию через Telegram-бота и веб-чат на сайте.

### Краткое описание функциональности

- **Для клиентов:**
  - Быстрая и удобная запись на услуги через Telegram-бота или чат на сайте
  - Получение мгновенных консультаций по услугам, ценам и акциям
  - Напоминания о записи и поддержка 24/7

- **Для администратора:**
  - Автоматическое получение всех заявок и вопросов в служебный Telegram-чат
  - Ведение и контроль записей через Google Sheets
  - Уведомления о новых клиентах и возможность быстро связаться с ними
  - Минимум рутины, максимум времени для работы с гостями

**Company1 Assistant** делает процесс записи и коммуникации простым, быстрым и современным — как для клиентов, так и для сотрудников салона!

---

Полнофункциональный AI-ассистент для салона красоты с интеграцией в Telegram и веб-чат на Tilda.

## 🚀 Быстрый старт

```bash
# Проверка всех систем
./scripts/test_all_systems.sh

# Управление сервисами
./scripts/quick_commands.sh status
```

## 📁 Структура проекта

```
project/
├── 🔧 Основные файлы
│   ├── main.py              # Flask приложение
│   ├── functions.py         # Вспомогательные функции
│   ├── requirements.txt     # Python зависимости
│   ├── .env                # Переменные окружения

│
├── 📄 widgets/             # Виджеты для Tilda
│   └── tilda_widget_FINAL_FALLBACK.html  # ⭐ ЕДИНСТВЕННЫЙ ВИДЖЕТ
│
├── 🛠️ scripts/             # Скрипты управления
│   ├── quick_commands.sh     # Основные команды
│   ├── test_all_systems.sh   # Полное тестирование
│   ├── health_check.sh       # Мониторинг здоровья
│   └── start_flask.sh        # Запуск Flask
│
└── 📦 archive/             # Архивные файлы
    └── DNS_FALLBACK_SOLUTION.md  # История решения DNS проблемы
```

## 🌐 API Endpoints

- **HTTPS API:** `https://innov-ai.ru/webchat`
- **Health Check:** `https://innov-ai.ru/health`
- **Telegram Webhook:** `https://innov-ai.ru/webhook`

## 🤖 Интеграции

### Telegram Bot
- **Bot:** `@universal_company1_bot`
- **Группа:** Настроена для уведомлений
- **Webhook:** HTTPS настроен

### Tilda Web Chat
- **Основной виджет:** `widgets/tilda_widget_FINAL_FALLBACK.html`
- **CORS:** Полностью настроен
- **SSL:** Let's Encrypt сертификат

### Google Sheets
- **Автосохранение** заявок
- **API интеграция** настроена

## 🔧 Управление

### Основные команды:
```bash
./scripts/quick_commands.sh status      # Статус всех сервисов
./scripts/quick_commands.sh logs        # Просмотр логов
./scripts/quick_commands.sh test        # Тест API
./scripts/quick_commands.sh health      # Health check
./scripts/quick_commands.sh update-widget # Информация о виджетах
```

### Системные сервисы:
- `company1-flask.service` - Flask приложение
- `nginx` - Reverse proxy с SSL

## 📊 Мониторинг

- **Health checks:** Каждые 5 минут
- **SSL renewal:** Автоматическое обновление
- **Логи:** `/var/log/company1/`

## 🎯 Использование виджетов на Tilda

1. **Откройте Tilda редактор**
2. **Добавьте блок "T123 - HTML"**
3. **Скопируйте код** из `widgets/tilda_widget_FINAL_FALLBACK.html`
4. **Сохраните и опубликуйте**

## 🔐 Безопасность

- ✅ HTTPS с автообновлением SSL
- ✅ CORS правильно настроен
- ✅ Переменные окружения в .env
- ✅ Системные сервисы с автозапуском

## 🆘 Устранение неполадок

```bash
# Перезапуск всех сервисов
sudo systemctl restart company1-flask.service nginx

# Проверка логов
journalctl -u company1-flask.service -f

# Полное тестирование
./scripts/test_all_systems.sh
```