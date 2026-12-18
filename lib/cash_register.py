#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self.discount = discount
    self.total = 0
    self.items = []
    self.previous_transactions = []

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if type(value) is int and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    #Calculate the total price
    self.total += price * quantity

    #Add the item to the items list
    self.items.extend([item] * quantity)

    #Record the transaction
    transaction = {
      "item": item,
      "price": price,
      "quantity": quantity
    }

    self.previous_transactions.append(transaction)


  def apply_discount(self):
    if self.discount > 0:
      discount_amount = self.total * (self.discount / 100)

      self.total -= discount_amount
      print(f"After the discount, the total comes to ${self.total:g}.")

    else:
      print("There is no discount to apply.")

  def void_last_transaction(self):
    if self.previous_transactions:
      transaction = self.previous_transactions.pop()

      #retrieve the transaction details
      item = transaction["item"]
      price = transaction["price"]
      quantity = transaction["quantity"]

      #Subtract the transcaction amount
      self.total -= price * quantity

      #Remove the corresponding items
      for _ in range(quantity):
        self.items.remove(item)

    else:
      print("There is no transaction to void.")
