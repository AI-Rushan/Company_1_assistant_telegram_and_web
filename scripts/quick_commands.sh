#!/bin/bash
# Быстрые команды для управления сервером Company1

echo "🖥️  БЫСТРЫЕ КОМАНДЫ COMPANY1 BEAUTY SALON ASSISTANT"
echo "================================================="

case "$1" in
    "status"|"s")
        echo "📊 Статус сервисов:"
        systemctl status company1-flask.service --no-pager -l | head -10
        echo
        echo "🌐 Доступность API:"
        curl -s -o /dev/null -w "Health check: HTTP %{http_code} (время ответа: %{time_total}s)\n" http://localhost:5010/health
        ;;
    
    "restart"|"r")
        echo "🔄 Перезапуск сервисов..."
        systemctl restart company1-flask.service
        sleep 2
        systemctl status company1-flask.service --no-pager | head -5
        echo "✅ Перезапуск завершен"
        ;;
    
    "logs"|"l")
        echo "📋 Логи Flask сервиса (последние 20 строк):"
        journalctl -u company1-flask.service -n 20 --no-pager
        ;;
    
    "follow"|"f")
        echo "📋 Следим за логами в реальном времени (Ctrl+C для выхода):"
        journalctl -u company1-flask.service -f
        ;;
    
    "test"|"t")
        echo "🧪 Тестирование API:"
        echo "Health check:"
        curl -X GET http://94.141.101.48:5010/health
        echo
        echo
        echo "Web chat test:"
        curl -X POST http://94.141.101.48:5010/webchat \
          -H "Content-Type: application/json" \
          -d '{"user_id": "test_cli", "message": "Тест из командной строки"}' \
          2>/dev/null | python3 -c "
import json, sys
try:
    data = json.load(sys.stdin)
    print('✅ Ответ получен:', data.get('response', 'Нет ответа')[:100] + '...')
except:
    print('❌ Ошибка при получении ответа')
"
        ;;
    
    "health"|"h")
        echo "🏥 Полная проверка здоровья:"
        /root/project/health_check.sh
        ;;
    
    "info"|"i")
        echo "ℹ️  Информация о сервере:"
        /root/project/server_info.sh
        ;;
    
    "backup"|"b")
        BACKUP_FILE="/root/company1-backup-$(date +%Y%m%d-%H%M%S).tar.gz"
        echo "💾 Создание резервной копии..."
        tar -czf "$BACKUP_FILE" /root/project/ 2>/dev/null
        echo "✅ Бэкап создан: $BACKUP_FILE"
        echo "📦 Размер: $(du -h "$BACKUP_FILE" | cut -f1)"
        ;;
    
    "update-widget"|"w")
        echo "🎉 ПРОБЛЕМЫ РЕШЕНЫ + DNS FALLBACK!"
        echo "🔐 HTTPS API: https://innov-ai.ru/webchat"
        echo "🛠️ CORS исправлен + DNS fallback система"
        echo
        echo "📄 ВИДЖЕТЫ ДЛЯ РАЗНЫХ СИТУАЦИЙ:"
        echo "⭐ widgets/tilda_widget_FINAL_FALLBACK.html - ЕДИНСТВЕННЫЙ ВИДЖЕТ!"
        echo
        echo "✅ ПРЕИМУЩЕСТВА FALLBACK ВЕРСИИ:"
        echo "  • Автоматический поиск рабочего endpoint"
        echo "  • Переключение при DNS проблемах"
        echo "  • Детальная диагностика в консоли"
        echo "  • Индикаторы состояния подключения"
        echo
        echo "📊 Статус API:"
        curl -s -o /dev/null -w "HTTPS API: %{http_code}\n" https://innov-ai.ru/health
        curl -s -o /dev/null -w "DNS через Google: " && dig +short innov-ai.ru @8.8.8.8
        echo
        echo "🚀 Если есть DNS проблемы - используйте FALLBACK версию!"
        ;;
    
    "env"|"e")
        echo "⚙️  Переменные окружения:"
        echo "Flask порт: $(grep PORT /root/project/.env | cut -d= -f2)"
        echo "Telegram токен: $(grep TELEGRAM_BOT_TOKEN /root/project/.env | cut -d= -f2 | cut -c1-20)..."
        echo "OpenAI ключ: $(grep OPENAI_API_KEY /root/project/.env | cut -d= -f2 | cut -c1-20)..."
        echo "Google Sheet ID: $(grep GOOGLE_SHEET_ID /root/project/.env | cut -d= -f2)"
        ;;
    
    "webhook"|"hook")
        TOKEN=$(grep TELEGRAM_BOT_TOKEN /root/project/.env | cut -d= -f2)
        echo "🔗 Установка Telegram webhook:"
        echo "Команда для установки:"
        echo "curl -X POST \"https://api.telegram.org/bot$TOKEN/setWebhook\" \\"
        echo "  -H \"Content-Type: application/json\" \\"
        echo "  -d '{\"url\": \"http://94.141.101.48:5010/webhook\"}'"
        echo
        read -p "Выполнить сейчас? (y/N): " -n 1 -r
        echo
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            curl -X POST "https://api.telegram.org/bot$TOKEN/setWebhook" \
              -H "Content-Type: application/json" \
              -d '{"url": "http://94.141.101.48:5010/webhook"}'
            echo
            echo "✅ Webhook установлен"
        fi
        ;;
    
    "help"|*)
        echo "Доступные команды:"
        echo
        echo "📊 МОНИТОРИНГ:"
        echo "  status|s     - Статус сервисов и API"
        echo "  health|h     - Полная проверка здоровья"
        echo "  info|i       - Информация о сервере"
        echo "  logs|l       - Последние логи"
        echo "  follow|f     - Логи в реальном времени"
        echo
        echo "🔧 УПРАВЛЕНИЕ:"
        echo "  restart|r    - Перезапуск сервисов"
        echo "  test|t       - Тестирование API"
        echo "  env|e        - Просмотр переменных окружения"
        echo
        echo "🔗 ИНТЕГРАЦИЯ:"
        echo "  webhook|hook - Настройка Telegram webhook"
        echo "  update-widget|w - Информация о Tilda виджете"
        echo
        echo "💾 ОБСЛУЖИВАНИЕ:"
        echo "  backup|b     - Создание резервной копии"
        echo "  help         - Эта справка"
        echo
        echo "Примеры использования:"
        echo "  ./quick_commands.sh status"
        echo "  ./quick_commands.sh restart"
        echo "  ./quick_commands.sh test"
        ;;
esac