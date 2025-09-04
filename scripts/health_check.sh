#!/bin/bash
# Скрипт проверки здоровья сервисов Company1

echo "🔍 Проверка сервисов Company1 Beauty Salon Assistant"
echo "=================================================="

# Проверка Flask приложения
echo -n "Flask приложение (порт 5010): "
if curl -s http://localhost:5010/health > /dev/null; then
    echo "✅ Работает"
    FLASK_STATUS="OK"
else
    echo "❌ Не работает"
    FLASK_STATUS="FAIL"
fi

# Проверка systemd сервиса
echo -n "Systemd сервис: "
if systemctl is-active --quiet company1-flask.service; then
    echo "✅ Активен"
    SYSTEMD_STATUS="OK"
else
    echo "❌ Неактивен"
    SYSTEMD_STATUS="FAIL"
fi

# Проверка портов
echo -n "Порт 5010: "
if netstat -tuln | grep -q ":5010"; then
    echo "✅ Открыт"
    PORT_STATUS="OK"
else
    echo "❌ Закрыт"
    PORT_STATUS="FAIL"
fi

# Проверка логов
echo -n "Логи: "
if [ -f "/var/log/company1/flask.log" ]; then
    echo "✅ Доступны"
    LOG_STATUS="OK"
else
    echo "❌ Недоступны"
    LOG_STATUS="FAIL"
fi

echo
echo "📊 Сводка:"
echo "Flask: $FLASK_STATUS | Systemd: $SYSTEMD_STATUS | Port: $PORT_STATUS | Logs: $LOG_STATUS"

# Возвращаем код ошибки если что-то не работает
if [ "$FLASK_STATUS" != "OK" ] || [ "$SYSTEMD_STATUS" != "OK" ] || [ "$PORT_STATUS" != "OK" ]; then
    exit 1
fi

echo "✅ Все сервисы работают нормально!"
exit 0