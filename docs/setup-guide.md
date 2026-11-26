# Руководство по настройке

## Общая конфигурация

Проект настроен для работы с локальной моделью Qwen3-Coder-30B-A3B-Instruct через LM Studio.

## Настройка LM Studio

1. Убедитесь, что LM Studio запущен
2. Модель `Qwen3-Coder-30B-A3B-Instruct` загружена и доступна на порту `1234`
3. Проверьте, что модель работает:
   ```bash
   curl http://localhost:1234/v1/models
   ```

## Настройка Cline

### Основные параметры

Файл конфигурации: `.cline/config.json`

```json
{
    "model": "Qwen3-Coder-30B-A3B-Instruct",
    "api_base": "http://localhost:1234",
    "temperature": 0.7,
    "max_tokens": 2048,
    "top_p": 0.9,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "grill_enabled": true,
    "gsd_enabled": true,
    "local_model_path": "models/Qwen3-Coder-30B-A3B-Instruct"
}
```

### Grill и GSD

- **Grill**: Уточнение требований
- **GSD**: Планирование разработки

Конфигурации находятся в:
- `.cline/grill_config.json`
- `.cline/gsd_config.json`

## Проверка конфигурации

Проверьте, что все компоненты работают:

```bash
# Проверка подключения к LM Studio
curl http://localhost:1234/v1/models

# Проверка конфигурации Cline
cline config

# Проверка доступности моделей
cline model list
```

## Использование

### Grill (Уточнение требований)

```bash
cline --plan "Уточнить требования для нового функционала"
```

### GSD (Планирование разработки)

```bash
cline --plan "Создать план разработки для новой функции"
```

## Требования

- Python 3.8+
- Установленные зависимости из `requirements.txt`
- LM Studio с моделью Qwen3-Coder-30B-A3B-Instruct