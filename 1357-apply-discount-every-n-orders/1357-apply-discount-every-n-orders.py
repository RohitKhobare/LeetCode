class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount_factor = (100 - discount) / 100.0
        self.prices = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = sum(self.prices[p] * a for p, a in zip(product, amount))
        if self.count % self.n == 0:
            return bill * self.discount_factor
        return float(bill)
