#!/bin/bash
# Скрипт запуска Flask приложения Company1 Beauty Salon Assistant

set -e

# Переходим в директорию проекта
cd /root/project

# Загружаем переменные окружения
export $(cat .env | xargs)

# Проверяем наличие необходимых файлов
if [ ! -f "credentials.json" ]; then
    echo "Ошибка: Не найден файл credentials.json для Google Sheets"
    exit 1
fi

if [ ! -f ".env" ]; then
    echo "Ошибка: Не найден файл .env с переменными окружения"
    exit 1
fi

# Создаем директорию для логов если её нет
mkdir -p /var/log/company1

# Запускаем Flask приложение
echo "Запуск Flask приложения Company1 Beauty Salon Assistant..."
python3 main.py 2>&1 | tee /var/log/company1/flask.log