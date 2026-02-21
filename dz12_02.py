class FundsError(Exception):
    pass

def validate_name(name):
    if not name or name.strip() == "":
        raise ValueError("Имя не может быть пустым")
    return name.strip()

def validate_age(age):
    try:
        age = int(age)
    except ValueError:
        raise ValueError("Возраст должен быть числом")
    
    if age < 12:
        raise ValueError("Слишком маленький возраст")
    return age

def validate_tickets(count):
    try:
        count = int(count)
    except ValueError:
        raise ValueError("Некорректное количество билетов")
    
    if count <= 0 or count > 5:
        raise ValueError("Некорректное количество билетов")
    return count

def validate_budget(budget):
    try:
        budget = float(budget)
    except ValueError:
        raise ValueError("Некорректный бюджет")
    
    if budget < 0:
        raise ValueError("Некорректный бюджет")
    return budget

def calculate_total(count):
    price_per_ticket = 500
    return count * price_per_ticket

def main():
    print("=== Бронирование билетов ===")
    
    try:
        name = input("Введите ваше имя: ")
        name = validate_name(name)
        
        age = input("Введите ваш возраст: ")
        age = validate_age(age)
        
        tickets = input("Введите количество билетов (1-5): ")
        tickets = validate_tickets(tickets)
        
        budget = input("Сколько денег вы кладёте для оплаты? ")
        budget = validate_budget(budget)
        
        total_cost = calculate_total(tickets)
        print(f"\nСтоимость {tickets} билет(ов): {total_cost} руб.")
        
        if budget < total_cost:
            raise FundsError(f"Недостаточно денег! Нужно: {total_cost} руб., у вас: {budget} руб.")
        
        change = budget - total_cost
        print(f"Оплата прошла успешно!")
        print(f"Сдача: {change} руб.")
        print(f"Спасибо за покупку, {name}!")
        
    except ValueError as e:
        print(f"Ошибка ввода: {e}")
    except FundsError as e:
        print(f"Ошибка оплаты: {e}")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")

if __name__ == "__main__":
    main()