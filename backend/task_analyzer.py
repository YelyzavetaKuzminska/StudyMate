def classify_task(text: str):
    if any(word in text for word in ["іспит", "екзамен", "контрольн", "тест"]):
        return (
            "Підготовка до перевірки знань",
            "Розділи матеріал на теми, повторюй щодня та перевіряй себе тестами."
        )

    if any(word in text for word in ["прочитати", "книга", "стаття", "конспект"]):
        return (
            "Читання та опрацювання матеріалу",
            "Читай невеликими частинами та записуй основні думки."
        )

    if any(word in text for word in ["код", "програм", "лабораторн", "проєкт"]):
        return (
            "Практичне завдання",
            "Розбий роботу на етапи, почни з простого та перевір результат."
        )

    return (
        "Загальне навчальне завдання",
        "Визнач мету, склади план і виділи час для виконання."
    )


def detect_priority(text: str):
    priority_text = text.replace("не терміново", "").replace("не термінове", "")

    if any(word in priority_text for word in ["терміново", "сьогодні", "завтра", "дедлайн", "негайно"]):
        return "Високий"

    if any(word in text for word in ["не терміново", "не термінове", "за бажанням", "додатков", "вільний час"]):
        return "Низький"

    return "Середній"


def analyze_task_text(task: str):
    text = task.strip().lower()
    category, recommendation = classify_task(text)
    priority = detect_priority(text)

    return category, f"{recommendation} Пріоритет: {priority}."
