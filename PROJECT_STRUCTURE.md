# 📁 Структура проекта Company1 Assistant

## 🎯 **ФИНАЛЬНАЯ ОРГАНИЗАЦИЯ**

```
/root/project/
├── 🔧 ОСНОВНЫЕ ФАЙЛЫ СИСТЕМЫ
│   ├── main.py              # Flask приложение (основа системы)
│   ├── functions.py         # Вспомогательные функции
│   ├── requirements.txt     # Python зависимости
│   ├── .env                # Переменные окружения (секреты)

│   ├── ngrok.yml           # Конфигурация ngrok (резерв)
│   └── README.md           # Главная документация
│
├── 📄 widgets/ (ГОТОВЫЕ ВИДЖЕТЫ ДЛЯ TILDA)
│   └── tilda_widget_FINAL_FALLBACK.html  # ⭐ ЕДИНСТВЕННЫЙ ВИДЖЕТ (DNS fallback)
│
├── 🛠️ scripts/ (СКРИПТЫ УПРАВЛЕНИЯ)
│   ├── quick_commands.sh     # 🎯 Основные команды (./scripts/quick_commands.sh)
│   ├── test_all_systems.sh   # 🧪 Полное тестирование системы
│   ├── health_check.sh       # 💊 Мониторинг здоровья (cron job)
│   ├── start_flask.sh        # ▶️ Запуск Flask приложения

│   └── server_info.sh        # 📊 Информация о сервере
│
└── 📦 archive/ (АРХИВНЫЕ ФАЙЛЫ)
    └── DNS_FALLBACK_SOLUTION.md       # 🌐 История решения DNS проблемы
```

---

## 🎯 **ОСНОВНЫЕ ФАЙЛЫ ДЛЯ ИСПОЛЬЗОВАНИЯ**

### **1. Веб-чат на Tilda:**
- **`widgets/tilda_widget_FINAL_FALLBACK.html`** ⭐ **ИСПОЛЬЗУЙТЕ ЭТОТ!**
- Автоматический DNS fallback
- Работает на HTTPS без ошибок
- Детальная диагностика

### **2. Управление системой:**
- **`scripts/quick_commands.sh`** - все основные команды
- **`scripts/test_all_systems.sh`** - полное тестирование

### **3. Основная система:**
- **`main.py`** - Flask API сервер
- **`functions.py`** - интеграции (Telegram, Sheets, OpenAI)

---

## 🗑️ **УДАЛЕННЫЕ ФАЙЛЫ**

Убраны устаревшие и дублирующиеся файлы:
- ❌ `tilda_chat_widget.html` (первоначальная версия)
- ❌ `tilda_chat_widget_updated.html` (промежуточная)
- ❌ `tilda_chat_widget_FIXED.html` (старая исправленная)
- ❌ `tilda_chat_widget_HTTPS_COMPATIBLE.html` (экспериментальная)
- ❌ `tilda_widget_FINAL_HTTPS.html` (промежуточная HTTPS)
- ❌ `simple_chat.html` (тестовый чат)
- ❌ `cors_proxy.py` (неиспользуемый прокси)
- ❌ `check_assistant.py` (тестовый файл)
- ❌ `ключи доступа.txt` (небезопасный файл с секретами)

---

## 🔧 **КОМАНДЫ ДЛЯ РАБОТЫ**

```bash
# Основные команды (из корня проекта)
./scripts/quick_commands.sh status      # Статус системы
./scripts/quick_commands.sh update-widget # Информация о виджетах
./scripts/test_all_systems.sh          # Полное тестирование

# Управление сервисами
sudo systemctl status company1-flask.service
sudo systemctl status nginx

# Логи
journalctl -u company1-flask.service -f
```

---

## 📊 **РАЗМЕР ПРОЕКТА**

| Категория | Количество файлов | Описание |
|-----------|------------------|----------|
| 🔧 Основные файлы | 7 | Ядро системы |
| 📄 Виджеты | 3 | Готовые решения для Tilda |
| 🛠️ Скрипты | 6 | Автоматизация и управление |
| 📚 Документация | 8 | Подробные инструкции |
| **ИТОГО** | **24 файла** | Организованная структура |

---

## ✅ **РЕЗУЛЬТАТ ОЧИСТКИ**

- ✅ **Убрано 9 устаревших файлов**
- ✅ **Создана логичная структура директорий**
- ✅ **Удален небезопасный файл с ключами**
- ✅ **Обновлены пути в скриптах**
- ✅ **Создана главная документация**

**Проект готов к использованию и поддержке!** 🚀