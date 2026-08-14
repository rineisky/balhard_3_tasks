TAX = 18
REGISTRATION_FEE = 5
AGENCY_FEE = 500
DELIVERY_PRICE = 100


def car_price(price: float) -> float:
    """Возвращает стоимость автомобиля с наценками.

    :param price: стоимость автомобиля без наценок
    :return: Стоимость автомобиля с наценками
    """
    tax_cost = price * (TAX / 100)
    reg_cost = price * (REGISTRATION_FEE / 100)

    final_price = price + tax_cost + reg_cost + AGENCY_FEE + DELIVERY_PRICE

    return round(final_price, 2)


if __name__ == '__main__':
    price_val = float(input('Введите стоимость автомобиля: '))
    print(f'Стоимость с наценками: {car_price(price_val)}')
