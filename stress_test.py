import random


def main():
    numbers = [random.uniform(0, 100) for _ in range(1000)]
    total = sum(numbers)
    average = total / len(numbers)

    print(f"Количество чисел: {len(numbers)}")
    print(f"Сумма: {total:.2f}")
    print(f"Среднее: {average:.2f}")


if __name__ == "__main__":
    main()
