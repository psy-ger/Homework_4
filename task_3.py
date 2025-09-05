class GameEventException(Exception):
    """
    Исключение для обработки игровых событий.

    Args:
        event_type (str): Тип события (например, "death", "levelUp").
        details (dict): Детальная информация о событии.
    """

    def __init__(self, event_type: str, details: dict):
        """
        Инициализирует исключение игрового события с типом события и деталями.

        Args:
            event_type (str): Тип события (например, "death", "levelUp").
            details (dict): Детальная информация о событии.
        """
        self.event_type = event_type
        self.details = details
        super().__init__(f"Game event occurred: {event_type} - {details}")

    def __str__(self):
        return f"GameEventException: {self.event_type} | Details: {self.details}"

# Функция для симуляции различных игровых событий и генерации исключения


def simulate_game_event(event_type: str):
    """
    Генерирует игровое событие по типу и выбрасывает соответствующее исключение.

    Args:
        event_type (str): Тип игрового события ("death", "levelUp" или другое).

    Raises:
        GameEventException: Для любого игрового события, с деталями по типу события.

    Returns:
        None
    """
    if event_type == "death":
        raise GameEventException("death", {"reason": "sword strike"})
    elif event_type == "levelUp":
        raise GameEventException(
            "levelUp", {"new_level": 5, "xp_gained": 1200})
    else:
        raise GameEventException("unknown", {"info": "Неизвестное событие"})


def test_game_event_exception() -> None:
    """
    Тестирует обработку различных игровых событий и проверяет корректность свойств исключения.
    """
    try:
        simulate_game_event("death")
    except GameEventException as e:
        assert e.event_type == "death"
        assert e.details == {"reason": "sword strike"}
    else:
        assert False, "GameEventException not raised for 'death'"
    try:
        simulate_game_event("levelUp")
    except GameEventException as e:
        assert e.event_type == "levelUp"
        assert e.details == {"new_level": 5, "xp_gained": 1200}
    else:
        assert False, "GameEventException not raised for 'levelUp'"
    try:
        simulate_game_event("other")
    except GameEventException as e:
        assert e.event_type == "unknown"
        assert e.details == {"info": "Неизвестное событие"}
    else:
        assert False, "GameEventException not raised for 'other'"

    print("All GameEventException tests passed.")


if __name__ == "__main__":
    try:
        simulate_game_event("death")
    except GameEventException as e:
        print(f"Обработка события: {e}")

    try:
        simulate_game_event("levelUp")
    except GameEventException as e:
        print(f"Обработка события: {e}")

    try:
        simulate_game_event("other")
    except GameEventException as e:
        print(f"Обработка события: {e}")

    # Запуск тестов
    test_game_event_exception()
