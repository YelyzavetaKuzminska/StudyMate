Android Kotlin XML. Backend Python FastAPI Pydantic. HTTP JSON. AI аналіз тексту за правилами.

## Оновлення Lab 3

Backend визначає пріоритет за текстом завдання.
Android отримує рекомендацію через REST API
та виділяє пріоритет відповідним кольором.

## Архітектура Lab 4

Android (Kotlin/XML) взаємодіє з FastAPI через REST API.
Після успішного аналізу результат зберігається
у локальній базі SQLite через HistoryDatabase.kt.

Потік даних:
Android -> REST API -> FastAPI -> Android -> SQLite.

Перегляд та видалення історії виконуються локально.
Контракт REST API залишається незмінним.

## Оновлення Lab 5

main.py відповідає за REST API та перевірку вхідних даних.
task_analyzer.py містить логіку класифікації завдань,
визначення пріоритету та формування рекомендацій.
tests/test_main.py містить автоматизовані регресійні тести.
Контракт API залишився незмінним.

## Оновлена архітектура backend

- main.py — REST API та впровадження залежностей.
- models.py — DTO-моделі запитів і відповідей.
- domain.py — доменна модель TaskAnalysis.
- providers.py — TaskProvider, RealProvider та MockProvider.
- task_analyzer.py — бізнес-логіка аналізу завдань.
- tests/ — автоматизовані тести.

Залежності передаються через FastAPI Depends.
Контракт REST API залишився незмінним.

## Сервісний рівень

TaskService забезпечує взаємодію між REST API
та провайдерами аналізу завдань.

Послідовність взаємодії:
REST API → TaskService → TaskProvider.

Залежності передаються через FastAPI Depends.
Контракт REST API залишився незмінним.

## Обробка помилок backend

У разі виникнення винятку під час виклику
TaskService сервер повертає HTTP 503
та повідомлення про тимчасову недоступність сервісу.

Для порожнього завдання збережено HTTP 400.
Поточна реалізація використовує загальний except Exception.

## Власні винятки

Модуль errors.py містить базовий виняток
TaskAnalysisError та спеціалізований
ProviderUnavailableError.

TaskService перетворює винятки провайдера
на ProviderUnavailableError.

REST API обробляє конкретний тип винятку
та повертає HTTP 503.

Загальне перехоплення Exception залишається
на сервісному рівні.

## Конкретизація обробки винятків

TaskService перехоплює RuntimeError, ConnectionError
та TimeoutError і перетворює їх на
ProviderUnavailableError.

REST API повертає HTTP 503 для цього винятку.
Інші типи винятків поширюються без приховування.
Загальне перехоплення Exception видалено.

## Груповий аналіз завдань

Endpoint POST /analyze/batch приймає список
навчальних завдань та повертає список результатів.
Для аналізу повторно використовується TaskService.
Порожній список або порожнє завдання
спричиняє повернення HTTP 400.

## Централізована конфігурація

Модуль config.py визначає провайдера через
змінну середовища STUDYMATE_PROVIDER.

Підтримуються real та mock.
За замовчуванням використовується RealProvider.

ProviderUnavailableError централізовано
перетворюється на HTTP 503 через exception_handler.

Зовнішня AI-модель, API-ключі та мережевий
timeout не потрібні, оскільки аналіз локальний.
