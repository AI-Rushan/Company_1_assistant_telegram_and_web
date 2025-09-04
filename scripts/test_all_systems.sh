#!/bin/bash
# Полный тест всех систем Company1 Assistant

echo "🧪 ПОЛНОЕ ТЕСТИРОВАНИЕ COMPANY1 ASSISTANT"
echo "=========================================="

# Тест 1: Flask API
echo "📡 1. Тестируем Flask API..."
HEALTH_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" https://innov-ai.ru/health)
if [ "$HEALTH_RESPONSE" == "200" ]; then
    echo "✅ Health check: OK ($HEALTH_RESPONSE)"
else
    echo "❌ Health check: FAILED ($HEALTH_RESPONSE)"
fi

# Тест 2: Web Chat API
echo "💬 2. Тестируем Web Chat API..."
WEBCHAT_RESPONSE=$(curl -s -X POST https://innov-ai.ru/webchat \
    -H "Content-Type: application/json" \
    -d '{"user_id":"test_all_systems","message":"Тест веб-чата"}' \
    -w "%{http_code}")

if [[ "$WEBCHAT_RESPONSE" == *"200" ]]; then
    echo "✅ Web Chat API: OK"
else
    echo "❌ Web Chat API: FAILED"
fi

# Тест 3: CORS
echo "🔄 3. Тестируем CORS..."
CORS_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" \
    -X OPTIONS https://innov-ai.ru/webchat \
    -H "Origin: https://project14279009.tilda.ws" \
    -H "Access-Control-Request-Method: POST" \
    -H "Access-Control-Request-Headers: Content-Type")

if [ "$CORS_RESPONSE" == "204" ]; then
    echo "✅ CORS preflight: OK ($CORS_RESPONSE)"
else
    echo "❌ CORS preflight: FAILED ($CORS_RESPONSE)"
fi

# Тест 4: Telegram Bot API
echo "🤖 4. Тестируем Telegram Bot..."
BOT_RESPONSE=$(curl -s "https://api.telegram.org/bot8269946028:AAG_oe9l3EtcOCQpoM34lAKoVOD37IbfmNA/getMe")
if [[ "$BOT_RESPONSE" == *'"ok":true'* ]]; then
    echo "✅ Telegram Bot: OK"
else
    echo "❌ Telegram Bot: FAILED"
fi

# Тест 5: Webhook
echo "📨 5. Тестируем Telegram Webhook..."
WEBHOOK_RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" \
    -X POST https://innov-ai.ru/webhook \
    -H "Content-Type: application/json" \
    -d '{
        "update_id": 999999,
        "message": {
            "message_id": 12345,
            "from": {"id": 111111, "first_name": "Test", "username": "test"},
            "chat": {"id": 111111, "type": "private"},
            "date": 1756909200,
            "text": "Системный тест"
        }
    }')

if [ "$WEBHOOK_RESPONSE" == "200" ]; then
    echo "✅ Telegram Webhook: OK ($WEBHOOK_RESPONSE)"
else
    echo "❌ Telegram Webhook: FAILED ($WEBHOOK_RESPONSE)"
fi

# Тест 6: SSL сертификат
echo "🔐 6. Проверяем SSL сертификат..."
SSL_EXPIRY=$(openssl x509 -in /etc/letsencrypt/live/innov-ai.ru/cert.pem -text -noout | grep "Not After" | cut -d: -f2-)
echo "✅ SSL сертификат действует до:$SSL_EXPIRY"

# Тест 7: DNS
echo "🌐 7. Проверяем DNS..."
DNS_RESULT=$(dig +short innov-ai.ru @8.8.8.8)
if [ "$DNS_RESULT" == "94.141.101.48" ]; then
    echo "✅ DNS резолв: OK ($DNS_RESULT)"
else
    echo "❌ DNS резолв: ПРОБЛЕМА ($DNS_RESULT)"
fi

# Тест 8: Системные сервисы
echo "⚙️  8. Проверяем сервисы..."
if systemctl is-active --quiet company1-flask.service; then
    echo "✅ Flask Service: ACTIVE"
else
    echo "❌ Flask Service: INACTIVE"
fi

if systemctl is-active --quiet nginx; then
    echo "✅ Nginx Service: ACTIVE"
else
    echo "❌ Nginx Service: INACTIVE"
fi

# Итоговая статистика
echo ""
echo "📊 ИТОГОВАЯ СТАТИСТИКА:"
echo "========================"
echo "🔗 HTTPS API: https://innov-ai.ru/webchat"
echo "🤖 Telegram Bot: @universal_company1_bot"
echo "📧 Webhook URL: https://innov-ai.ru/webhook"
echo "🌐 Домен: innov-ai.ru → 94.141.101.48"
echo "🔐 SSL: Let's Encrypt (автообновление)"
echo ""
echo "📄 ГОТОВЫЕ ВИДЖЕТЫ:"
echo "⭐ tilda_widget_FINAL_FALLBACK.html (с DNS fallback)"
echo "🔧 tilda_widget_FINAL_FIXED.html (стабильная версия)"
echo ""
echo "🎉 ВСЕ СИСТЕМЫ ПРОТЕСТИРОВАНЫ!"