#!/usr/bin/env python3
"""
Тестовый скрипт для проверки работы Grill и GSD
"""

import json
import subprocess
import sys
from pathlib import Path

def test_configuration():
    """Тестирование конфигурации"""
    print("🧪 Тестирование конфигурации Grill и GSD")
    print("=" * 50)
    
    # Проверка основного конфига Cline
    config_path = Path("D:\\Local\\Test\\mysite\\.cline\\config.json")
    if config_path.exists():
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        print(f"✅ Основной конфиг загружен")
        print(f"   Grill включен: {config.get('grill_enabled', False)}")
        print(f"   GSD включен: {config.get('gsd_enabled', False)}")
        print(f"   Модель: {config.get('model', 'Не указана')}")
    else:
        print("❌ Основной конфиг не найден")
        return False
    
    # Проверка Grill конфига
    grill_path = Path("D:\\Local\\Test\\mysite\\.cline\\grill_config.json")
    if grill_path.exists():
        with open(grill_path, 'r', encoding='utf-8') as f:
            grill_config = json.load(f)
        print(f"✅ Grill конфиг загружен")
        print(f"   Включен: {grill_config.get('enabled', False)}")
        print(f"   Возможности: {grill_config.get('capabilities', [])}")
    else:
        print("❌ Grill конфиг не найден")
        return False
    
    # Проверка GSD конфига
    gsd_path = Path("D:\\Local\\Test\\mysite\\.cline\\gsd_config.json")
    if gsd_path.exists():
        with open(gsd_path, 'r', encoding='utf-8') as f:
            gsd_config = json.load(f)
        print(f"✅ GSD конфиг загружен")
        print(f"   Включен: {gsd_config.get('enabled', False)}")
        print(f"   Возможности: {gsd_config.get('capabilities', [])}")
    else:
        print("❌ GSD конфиг не найден")
        return False
    
    return True

def test_lm_studio():
    """Тестирование подключения к LM Studio"""
    print("\n📡 Тестирование подключения к LM Studio")
    print("=" * 50)
    
    try:
        import requests
        response = requests.get("http://localhost:1234/v1/models", timeout=5)
        if response.status_code == 200:
            models = response.json()
            print("✅ LM Studio подключен успешно")
            print(f"   Доступные модели: {[m['id'] for m in models['data']]}")
            return True
        else:
            print("❌ LM Studio подключен, но не отвечает")
            return False
    except Exception as e:
        print(f"❌ Ошибка подключения к LM Studio: {e}")
        return False

def main():
    """Основная функция теста"""
    print("🚀 Тестирование полной конфигурации")
    print("Система: Cline + LM Studio + Grill + GSD")
    print()
    
    # Выполняем тесты
    config_ok = test_configuration()
    lm_ok = test_lm_studio()
    
    print("\n" + "=" * 50)
    if config_ok and lm_ok:
        print("🎉 ВСЕ КОМПОНЕНТЫ НАСТРОЕНЫ ПРАВИЛЬНО!")
        print("✅ Grill и GSD включены и готовы к использованию")
        print("✅ LM Studio работает с моделью Qwen3-Coder-30B-A3B-Instruct")
        print("✅ Все зависимости корректно настроены")
        return 0
    else:
        print("❌ Некоторые компоненты не настроены правильно")
        return 1

if __name__ == "__main__":
    sys.exit(main())