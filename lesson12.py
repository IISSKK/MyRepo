class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __str__(self):
        return f"{self.amount} {self.currency}"

    def __repr__(self):
        return f"{self.amount} {self.currency}"


    def __eq__(self, other):
            return self.amount == other.amount

    def __it__(self, other):
        return self.amount < other.amount

    def __gt__(self, other):
        return self.amount > other.amount


    def __ad__(self, other):
        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, other):
        return Money(self.amount * other.amount, self.currency)

    print('hello')
