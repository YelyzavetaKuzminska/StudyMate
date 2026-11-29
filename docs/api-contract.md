GET /health. POST /analyze. Input: task. Output: category, recommendation. Empty task: HTTP 400.

## Оновлення Lab 3

POST /analyze зберігає попередню структуру JSON.
Пріоритет передається у полі recommendation.
Можливі значення: Високий, Середній, Низький.

## POST /analyze/batch

Запит:
{"tasks":["Завдання 1","Завдання 2"]}

Успішна відповідь: HTTP 200.
Поле results містить список результатів аналізу.

HTTP 400 — порожній список або порожнє завдання.
