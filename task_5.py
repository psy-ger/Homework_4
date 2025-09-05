class InsufficientFundsException(Exception):
    """
    Исключение, возникающее при попытке провести операцию с недостаточным балансом.

    Args:
        required_amount (float): Необходимая сумма для операции.
        current_balance (float): Текущий баланс счета.
        currency (str, optional): Валюта счета.
        transaction_type (str, optional): Тип транзакции (например, "withdrawal", "purchase").
    """

    def __init__(
        self,
        required_amount: float,
        current_balance: float,
        currency: str = "UAH",
        transaction_type: str = "transaction"
    ):
        self.required_amount = required_amount
        self.current_balance = current_balance
        self.currency = currency
        self.transaction_type = transaction_type
        super().__init__(
            f"Недостаточно средств для {transaction_type}: требуется {required_amount} {currency}, "
            f"доступно {current_balance} {currency}"
        )

    def __str__(self):
        return (f"InsufficientFundsException: Не хватает средств для {self.transaction_type}. "
                f"Требуется: {self.required_amount} {self.currency}, "
                f"доступно: {self.current_balance} {self.currency}")


def complete_transaction(
    amount: float,
    balance: float,
    currency: str = "UAH",
    transaction_type: str = "transaction"
) -> str:
    """
    Пытается завершить транзакцию, проверяя баланс.

    Args:
        amount (float): Сумма операции.
        balance (float): Текущий баланс.
        currency (str, optional): Валюта.
        transaction_type (str, optional): Тип транзакции.

    Raises:
        InsufficientFundsException: Если средств недостаточно.

    Returns:
        str: Сообщение об успешной операции.
    """
    if balance < amount:
        raise InsufficientFundsException(
            amount, balance, currency, transaction_type)
    return f"{transaction_type.capitalize()} на сумму {amount} {currency} успешно выполнена."


if __name__ == "__main__":

    try:
        print(complete_transaction(100, 200, "UAH", "withdrawal"))
    except InsufficientFundsException as e:
        print(e)

    try:
        print(complete_transaction(300, 150, "USD", "purchase"))
    except InsufficientFundsException as e:
        print(e)
