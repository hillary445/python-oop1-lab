#!/usr/bin/env python3

class Coffee:
    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size
    
    @size.setter
    def size(self, sizee):
        if sizee not in ['Small', 'Medium', 'Large']:
            print("Size must be small, medium or large")
        else:
            self._size = sizee

    def tip(self):
        self.price +=1
        print(f"\nThis coffee is great, here's a tip! {self.price}")

    def show_order(self):
        print(f'Customer received an order with coffee {size} with price of {price}')

size = input("Enter coffee size either, Small, Medium of Large: ")
price = int(input("Large coffe is $100, medium is $70 and small is $20: "))

customer1 = Coffee(size, price)
print(customer1.tip())
