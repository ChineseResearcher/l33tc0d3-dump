# counting - medium
class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.prod_price = dict()
        for i in range(len(products)):
            self.prod_price[products[i]] = prices[i]
        self.c, self.n = 0, n
        self.discnt_fac = (100 - discount) / 100

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.c += 1
        res = 0
        for i in range(len(product)):
            res += amount[i] * self.prod_price[product[i]]
        if self.c % self.n == 0:
            res *= self.discnt_fac
        return res

obj = Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100])

commands = ["getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
arguments = [[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]

for command, args in zip(commands, arguments):
    # Use getattr to dynamically call the method by its name
    func = getattr(obj, command)
    print('Calling Command:', '<', command, '>', f'With Arguments: {args}' if args else '')
    print('Output:', func(*args))