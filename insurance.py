class Insurance:
    def __init__(self, customer_name, phone):
        self.customer_name = customer_name
        self.phone = phone


class CarInsurance(Insurance):
    def __init__(self, customer_name, phone, car_year, engine, brand, experience):
        super().__init__(customer_name, phone)
        self.car_year = car_year
        self.engine = engine
        self.brand = brand
        self.experience = experience

    def calculate_price(self):
        price = 300000

        car_age = 2026 - self.car_year
        price = price + (car_age * 10000)

        if self.engine >= 3.0:
            price = price + 150000
        elif self.engine >= 2.0:
            price = price + 80000
        elif self.engine >= 1.6:
            price = price + 40000

        if self.brand == "BMW" or self.brand == "Mercedes":
            price = price + 100000

        if self.experience >= 10:
            price = price - 80000
        elif self.experience >= 5:
            price = price - 40000
        elif self.experience < 2:
            price = price + 70000

        return price
# hello