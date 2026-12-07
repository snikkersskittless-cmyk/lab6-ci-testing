class Shop:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price, quantity):
        if name == "":
            raise ValueError("Назва товару не може бути порожньою")
        if price <= 0:
            raise ValueError("Ціна повинна бути більшою за нуль")
        if quantity < 0:
            raise ValueError("Кількість не може бути від'ємною")
        self.products[name] = {"price": price, "quantity": quantity}

    def get_product(self, name):
        if name not in self.products:
            raise ValueError("Товар не знайдено")
        return self.products[name]

    def sell_product(self, name, quantity):
        if name not in self.products:
            raise ValueError("Товар не знайдено")
        if quantity <= 0:
            raise ValueError("Кількість повинна бути більшою за нуль")
        if self.products[name]["quantity"] < quantity:
            raise ValueError("Недостатньо товару на складі")
        self.products[name]["quantity"] -= quantity
        return self.products[name]["price"] * quantity

    def return_product(self, name, quantity):
        if name not in self.products:
            raise ValueError("Товар не знайдено")
        if quantity <= 0:
            raise ValueError("Кількість повинна бути більшою за нуль")
        self.products[name]["quantity"] += quantity

    def get_total_value(self):
        total = 0
        for name in self.products:
            product = self.products[name]
            total += product["price"] * product["quantity"]
        return total


def mul(a, b):
    return a * b
