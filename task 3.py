def sales_statistics(sales_list):
    total_income = {}

    for sale in sales_list:
        product = sale["продукт"]
        quantity = sale["кількість"]
        price = sale["ціна"]
        income = quantity * price

        total_income[product] = total_income.get(product, 0) + income

    print("Загальний дохід по продуктах:")
    for product, income in total_income.items():
        print(f"{product}: {income}")

    high_income_products = [product for product, income in total_income.items() if income > 1000]

    print("\nПродукти з доходом більше 1000:")
    print(high_income_products)

    return total_income, high_income_products


sales_data = [
    {"продукт": "Яблука", "кількість": 50, "ціна": 20},
    {"продукт": "Банани", "кількість": 30, "ціна": 15},
    {"продукт": "Апельсини", "кількість": 80, "ціна": 25},
    {"продукт": "Яблука", "кількість": 10, "ціна": 20},
]

sales_statistics(sales_data)