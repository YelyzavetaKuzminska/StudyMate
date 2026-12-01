# StudyMate — AI Backend

StudyMate — мобільний застосунок для допомоги студентам у виконанні навчальних завдань.

Сервер створений за допомогою Python та FastAPI. Він отримує навчальне завдання, визначає його категорію та повертає рекомендацію.

## Використані технології

- Python 3
- FastAPI
- Uvicorn
- Pydantic
- JSON
- Android (Kotlin)

 Запуск сервера

1. Відкрити Terminal у папці StudyMateBackend.
2. Створити віртуальне середовище командою: `python3 -m venv .venv`
3. Активувати середовище командою: `source .venv/bin/activate`
4. Встановити бібліотеки командою: `python -m pip install -r requirements.txt`
5. Запустити сервер командою: `uvicorn main:app --reload`

Документація API доступна за адресою:

http://127.0.0.1:8000/docs

 API сервера

GET /health — перевірка роботи сервера.

Успішна відповідь: `{"status":"ok"}`

POST /analyze — аналіз навчального завдання.

Приклад запиту:

`{"task":"Підготуватися до контрольної з математики"}`

Приклад відповіді:

`{"category":"Підготовка до перевірки знань","recommendation":"Розділи матеріал на теми, повторюй щодня та перевіряй себе тестами."}`

Якщо завдання порожнє або містить лише пробіли, сервер повертає помилку HTTP 400.

 Принцип роботи AI

У застосунку використовується простий алгоритм класифікації навчальних завдань за ключовими словами.

Система визначає чотири категорії:

1. Підготовка до перевірки знань.
2. Читання та опрацювання матеріалу.
3. Практичне завдання.
4. Загальне навчальне завдання.

Для кожної категорії формується відповідна рекомендація.

 Підключення Android

Android-застосунок надсилає POST-запити на адресу:

http://10.0.2.2:8000/analyze

Адреса 10.0.2.2 дозволяє Android-емулятору підключатися до локального сервера на MacBook.

 Тестування

Успішно перевірено:

- П'ять прикладів навчальних завдань.
- Обробку порожнього поля.
- Повідомлення про недоступність сервера.
- Повторний запит після відновлення сервера.

 Обмеження

- AI працює на основі ключових слів.
- Рекомендації є заздалегідь визначеними.
- Сервер запускається локально.
- Для локального тестування використовується HTTP.

 Подальший розвиток

У майбутньому планується додати дедлайни, синхронізацію історії та розширені AI-рекомендації.

## Laboratory Work 3 — Vibe Coding

### New functionality

- Automatic task priority detection.
- High priority — red.
- Medium priority — orange.
- Low priority — green.
- Existing REST API contract preserved.

### Backend setup

```bash
cd backend
python -m pip install fastapi uvicorn
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### Android setup

Open the android directory in Android Studio.
Synchronize Gradle and run the app on an Android emulator.
Backend URL: http://10.0.2.2:8000

### API verification

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"task":"Терміново здати лабораторну"}'
```

### Knowledge Base

- [Project overview](docs/project-overview.md)
- [Requirements](docs/requirements.md)
- [Architecture](docs/architecture.md)
- [API contract](docs/api-contract.md)
- [AI component](docs/ai-component.md)
- [Testing](docs/testing.md)
- [Known limitations](docs/known-limitations.md)
- [Decisions](docs/decisions.md)
- [AI instructions](docs/ai-instructions.md)
- [Plan comparison](docs/plan-comparison.md)
- [AI prompts](docs/prompts.md)

## Лабораторна робота 4 — локальне збереження даних

- Використання SQLite в Android.
- Автоматичне збереження успішних результатів аналізу.
- Перегляд історії завдань.
- Перегляд детальної інформації про запис.
- Видалення записів із підтвердженням.
- Збереження даних після перезапуску застосунку.
- Перегляд історії без підключення до сервера.
- Кольорове відображення пріоритетів.

Реалізація: feature/task-history.
Pull Request: #2.

## Лабораторна робота 5 — рефакторинг backend

- Винесено логіку аналізу завдань у модуль task_analyzer.py.
- Розділено класифікацію завдань та визначення пріоритету.
- Покращено структуру та читабельність коду.
- Збережено сумісність REST API.
- Додано 8 автоматизованих тестів pytest.
- До та після рефакторингу успішно пройдено 8 із 8 тестів.

Реалізація: feature/backend-refactoring.
Pull Request: #3.

## Dependency Injection та розділення моделей

- Створено інтерфейс TaskProvider.
- Реалізовано RealProvider та MockProvider.
- Впроваджено Dependency Injection через FastAPI Depends.
- Розділено DTO та доменні моделі.
- Збережено сумісність REST API.
- Успішно пройдено 9 із 9 автоматизованих тестів.

Реалізація: feature/backend-di.
Pull Request: #4.

## Сервісний рівень backend

- Створено окремий модуль service.py.
- Реалізовано клас TaskService.
- Впроваджено Dependency Injection для сервісного рівня.
- Збережено сумісність REST API.
- Успішно пройдено 10 із 10 автоматизованих тестів.

Реалізація: feature/backend-service.
Pull Request: #5.

## Контрольована обробка помилок backend

- Реалізовано обробку винятків провайдера.
- Додано повернення HTTP 503.
- Створено тестовий FailingProvider.
- Збережено сумісність успішних відповідей REST API.
- Успішно пройдено 11 із 11 автоматизованих тестів.

Реалізація: feature/backend-error-handling.
Pull Request: #6.

## Власні винятки backend

- Створено модуль errors.py.
- Реалізовано TaskAnalysisError та ProviderUnavailableError.
- Перенесено перетворення винятків до сервісного рівня.
- Збережено сумісність REST API.
- Успішно пройдено 12 із 12 автоматизованих тестів.

Реалізація: feature/backend-domain-errors.
Pull Request: #7.

## Уточнення обробки винятків backend

- Замінено загальне перехоплення Exception на конкретні типи винятків.
- Реалізовано обробку RuntimeError, ConnectionError та TimeoutError.
- Неочікувані винятки не приховуються.
- Успішно пройдено 15 із 15 автоматизованих тестів.

Реалізація: feature/backend-specific-errors.
Pull Request: #8.

## Груповий аналіз завдань

- Реалізовано POST /analyze/batch.
- Підтримується аналіз декількох завдань одним запитом.
- Додано перевірку вхідних даних.
- Успішно пройдено 18 із 18 тестів.

Реалізація: feature/backend-batch-analysis.
Pull Request: #9.

## Підсумок лабораторної роботи 5

Варіант Б — FastAPI Backend Architecture.

Обраний сценарій: аналіз навчального завдання,
визначення категорії, рекомендації та пріоритету.

Початкові проблеми:
- Поєднання REST API та логіки аналізу в main.py.
- Жорстка залежність від алгоритму аналізу.
- Відсутність окремого сервісного рівня.

Контрольне розширення: груповий аналіз завдань.

Підсумкове тестування: 18/18 успішних тестів.

### Запуск backend

cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000

### Запуск тестів

python -m pytest tests/ -q

## Конфігурація backend

STUDYMATE_PROVIDER=real — основний провайдер.
STUDYMATE_PROVIDER=mock — тестовий провайдер.

Конфігурація зберігається у backend/config.py.
Доменні помилки обробляються централізовано.

## Лабораторна робота №6

Реалізовано персоналізацію навчальних рекомендацій
відповідно до доступного часу користувача.

- Додано режими на 15, 30 та 60 хвилин.
- Реалізовано формування покрокового плану навчання.
- Збережено режим аналізу без обмеження часу.
- Оновлено інтерфейс Android-застосунку.
- Додано форматування рекомендацій та часових етапів.
- Збережено сумісність із локальною історією SQLite.
- Перевірено обробку помилок з'єднання.
- Успішно пройдено 27 автоматизованих тестів.
