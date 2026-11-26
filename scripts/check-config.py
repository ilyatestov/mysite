#!/usr/bin/env python3
"""
Скрипт проверки конфигурации проекта
"""

import json
import subprocess
import sys
import requests
from pathlib import Path

def check_lm_studio():
    """Проверить запущен ли LM Studio"""
    try:
        response = requests.get("http://localhost:1234/v1/models", timeout=5)
        if response.status_code == 200:
            models = response.json()
            print("✅ LM Studio запущен и доступен")
            print(f"   Доступные модели: {[m['id'] for m in models['data']]}")
            return True
        else:
            print("❌ LM Studio запущен, но не отвечает")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ LM Studio не запущен или недоступен")
        return False
    except Exception as e:
        print(f"❌ Ошибка при проверке LM Studio: {e}")
        return False

def check_cline_config():
    """Проверить конфигурацию Cline"""
    config_path = Path(".cline/config.json")
    if not config_path.exists():
        print("❌ Файл конфигурации Cline не найден")
        return False
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        print("✅ Конфигурация Cline найдена")
        print(f"   Модель: {config.get('model', 'Не указано')}")
        print(f"   API база: {config.get('api_base', 'Не указана')}")
        print(f"   Grill включен: {config.get('grill_enabled', False)}")
        print(f"   GSD включен: {config.get('gsd_enabled', False)}")
        return True
    except Exception as e:
        print(f"❌ Ошибка чтения конфигурации Cline: {e}")
        return False

def check_grill_config():
    """Проверить конфигурацию Grill"""
    config_path = Path(".cline/grill_config.json")
    if not config_path.exists():
        print("❌ Конфигурация Grill не найдена")
        return False
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        print("✅ Конфигурация Grill найдена")
        print(f"   Включена: {config.get('enabled', False)}")
        print(f"   Возможности: {config.get('capabilities', [])}")
        return True
    except Exception as e:
        print(f"❌ Ошибка чтения конфигурации Grill: {e}")
        return False

def check_gsd_config():
    """Проверить конфигурацию GSD"""
    config_path = Path(".cline/gsd_config.json")
    if not config_path.exists():
        print("❌ Конфигурация GSD не найдена")
        return False
    
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        print("✅ Конфигурация GSD найдена")
        print(f"   Включена: {config.get('enabled', False)}")
        print(f"   Возможности: {config.get('capabilities', [])}")
        return True
    except Exception as e:
        print(f"❌ Ошибка чтения конфигурации GSD: {e}")
        return False

def main():
    """Основная функция проверки"""
    print("🔧 Проверка конфигурации проекта")
    print("=" * 40)
    
    checks = [
        check_lm_studio,
        check_cline_config,
        check_grill_config,
        check_gsd_config
    ]
    
    results = []
    for check in checks:
        results.append(check())
        print()
    
    if all(results):
        print("🎉 Все компоненты настроены правильно!")
        return 0
    else:
        print("❌ Некоторые компоненты не настроены правильно")
        return 1

if __name__ == "__main__":
    sys.exit(main())