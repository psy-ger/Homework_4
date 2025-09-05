class InsufficientResourcesException(Exception):
    """
    Исключение, возникающее при недостатке ресурсов для выполнения действия.

    Args:
        required_resource (str): Название ресурса (например, "золото", "мана").
        required_amount (float): Необходимое количество ресурса.
        current_amount (float): Текущее количество ресурса у игрока.
    """

    def __init__(self, required_resource: str, required_amount: float, current_amount: float):
        self.required_resource = required_resource
        self.required_amount = required_amount
        self.current_amount = current_amount
        super().__init__(
            f"Недостаточно ресурса '{required_resource}': требуется {required_amount}, доступно {current_amount}"
        )

    def __str__(self):
        return (f"InsufficientResourcesException: Не хватает ресурса '{self.required_resource}'. "
                f"Требуется: {self.required_amount}, доступно: {self.current_amount}")


def perform_action(resource: str, required: float, current: float):
    """
    Проверяет наличие достаточного количества ресурса для действия.

    Args:
        resource (str): Название ресурса.
        required (float): Необходимое количество.
        current (float): Текущее количество.

    Raises:
        InsufficientResourcesException: Если ресурсов недостаточно.

    Returns:
        str: Сообщение об успешном выполнении действия.
    """
    if current < required:
        raise InsufficientResourcesException(resource, required, current)
    return f"Действие выполнено! Потрачено {required} {resource}."


if __name__ == "__main__":
    try:
        print(perform_action("золото", 50, 100))
    except InsufficientResourcesException as e:
        print(e)

    try:
        print(perform_action("мана", 30, 10))
    except InsufficientResourcesException as e:
        print(e)
