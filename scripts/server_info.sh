#!/bin/bash
# Скрипт получения информации о сервере Company1

echo "🖥️  ИНФОРМАЦИЯ О СЕРВЕРЕ COMPANY1 BEAUTY SALON ASSISTANT"
echo "========================================================="

echo
echo "📍 СЕТЕВАЯ ИНФОРМАЦИЯ:"
echo "Внешний IP: $(curl -s ifconfig.me || echo 'Недоступен')"
echo "Локальный IP: $(hostname -I | awk '{print $1}')"
echo "Hostname: $(hostname)"

echo
echo "🚀 СЕРВИСЫ:"
echo "Flask приложение: http://$(hostname -I | awk '{print $1}'):5010"
echo "Health check: http://$(hostname -I | awk '{print $1}'):5010/health"
echo "Webhook URL: http://$(hostname -I | awk '{print $1}'):5010/webhook"
echo "Web-chat URL: http://$(hostname -I | awk '{print $1}'):5010/webchat"

echo
echo "📊 СТАТУС СИСТЕМЫ:"
./health_check.sh | grep -E "(Flask|Systemd|Port|Logs)"

echo
echo "📋 СИСТЕМНАЯ ИНФОРМАЦИЯ:"
echo "OS: $(lsb_release -d | cut -f2)"
echo "Uptime: $(uptime -p)"
echo "Load Average: $(uptime | awk -F'load average:' '{print $2}')"
echo "Memory: $(free -h | awk '/^Mem:/ {print $3 "/" $2}')"
echo "Disk: $(df -h / | awk 'NR==2 {print $3 "/" $2 " (" $5 " used)"}')"

echo
echo "🔧 ПРОЦЕССЫ:"
echo "Flask processes: $(ps aux | grep '[p]ython3.*main.py' | wc -l)"
echo "Python memory usage: $(ps aux | grep '[p]ython3.*main.py' | awk '{sum+=$6} END {print sum/1024 " MB"}')"

echo
echo "📁 ФАЙЛЫ:"
echo "Project directory: /root/project"
echo "Log directory: /var/log/company1"
echo "Config files:"
echo "  ✓ .env"
echo "  ✓ credentials.json"
echo "  ✓ ngrok.yml"

echo
echo "⚡ БЫСТРЫЕ КОМАНДЫ:"
echo "Перезапуск: systemctl restart company1-flask.service"
echo "Логи: journalctl -u company1-flask.service -f"
echo "Статус: systemctl status company1-flask.service"
echo "Проверка: ./health_check.sh"