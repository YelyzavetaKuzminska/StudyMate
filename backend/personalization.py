def personalize_recommendation(
    category: str,
    recommendation: str,
    minutes: int | None
) -> str:
    if minutes is None:
        return recommendation

    durations = {
        15: (2, 10, 3),
        30: (5, 20, 5),
        60: (10, 40, 10)
    }

    activities = {
        "Практичне завдання": (
            "визнач етап роботи",
            "виконай основну частину",
            "перевір результат"
        ),
        "Читання та опрацювання матеріалу": (
            "переглянь структуру матеріалу",
            "прочитай матеріал",
            "запиши основні думки"
        ),
        "Підготовка до перевірки знань": (
            "обери теми",
            "повтори матеріал",
            "перевір себе тестами"
        )
    }

    steps = activities.get(category, (
        "визнач мету",
        "працюй над завданням",
        "підсумуй результат"
    ))

    plan = "; ".join(
        f"{duration} хв — {step}"
        for duration, step in zip(durations[minutes], steps)
    )

    base, separator, priority = recommendation.partition(
        "Пріоритет:"
    )

    result = (
        f"{base.strip()} "
        f"План на {minutes} хв: {plan}."
    )

    if separator:
        result += f" Пріоритет:{priority}"

    return result
