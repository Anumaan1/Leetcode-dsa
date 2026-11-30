class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        total = 0

        for i in range(len(product)):
            index = self.products.index(product[i])
            total += self.prices[index] * amount[i]

        if self.count % self.n == 0:
            total = total * (100 - self.discount) / 100

        return total