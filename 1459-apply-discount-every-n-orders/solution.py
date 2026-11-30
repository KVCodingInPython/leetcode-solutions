class Cashier(object):

    def __init__(self, n, discount, products, prices):
        """
        :type n: int
        :type discount: int
        :type products: List[int]
        :type prices: List[int]
        """
        self.n = n
        self.discount = discount
        self.products = products
        self.prices = prices
        self.count = 1
        

    def getBill(self, product, amount):
        """
        :type product: List[int]
        :type amount: List[int]
        :rtype: float
        """
        bill = 0.0
        # First calculate bill 
        for i in range(len(product)):
            for j in range(len(self.products)):
                if product[i] == self.products[j]:
                    item_price = self.prices[j]
                    break
            bill += (float(amount[i]) * float(item_price))
            print(bill)

        if self.count % self.n == 0 and self.count != 0:
            bill = bill * ((100 - self.discount) / 100.0)
             # Apply the discount

        bill_rounded = round(bill, 5)
        self.count += 1
        return bill_rounded


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
