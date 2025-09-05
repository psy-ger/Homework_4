
def average_from_file(filepath: str) -> float:
    """
    Считывает числа из файла и возвращает их среднее арифметическое.

    Args:
        filepath (str): Путь к файлу.

    Raises:
        FileNotFoundError: Если файл не найден.
        ValueError: Если в файле есть нечисловые данные.
        ZeroDivisionError: Если файл пустой.

    Returns:
        float: Среднее арифметическое чисел.
    """
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            if not lines:
                raise ZeroDivisionError("Файл пустой.")
            numbers = []
            for line in lines:
                line = line.strip()
                if line == '':
                    continue
                try:
                    numbers.append(float(line))
                except ValueError:
                    raise ValueError(f"Некорректные данные: '{line}'")
            if not numbers:
                raise ZeroDivisionError("Файл не содержит числовых данных.")
            return sum(numbers) / len(numbers)
    except FileNotFoundError:
        print("Ошибка: Файл не найден.")
        raise
    except ValueError as ve:
        print(f"Ошибка: {ve}")
        raise
    except ZeroDivisionError as zde:
        print(f"Ошибка: {zde}")
        raise


if __name__ == "__main__":
    try:
        avg = average_from_file('file_for_task_2.txt')
        print(f"Среднее арифметическое: {avg}")
    except Exception:
        pass
