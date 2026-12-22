# # 1 task - str
# text = "  Python Backend Developer  "
#
# result = len(text)
# print(result)
#
# upper_text = text.upper()
# print(upper_text)
#
# lower_text = text.lower()
# print(lower_text)
#
# new_text = text.strip()
#
# replace_text = text.replace("Backend", "AI")
# print(replace_text)
#
# split_text = text.split()
# print(split_text)
#
# text_join = "-".join(split_text)
#
# print(text_join)
# # Python-Backend-Developer
# # separator.join(iterable_of_strings) - КОНСТРУКЦИЯ
#
#
# # 2 task - str
# name = "Volodymyr"
# age = 25
# balance = 1234.56789
#
# print(f"My name is {name} and I am {age} years old.")
#
# print(f"{name=}, {age=}")
#
# print(f"{balance:.2f}")
# print(f"{balance:12.2f}")
# print(f"{balance:_>12.2f}")
#
# number = 255
#
# print(f"{number:#x}")
# print(f"{number:08b}")


# # 3 task - Collections
# products = ["Laptop", "Mouse", "Keyboard"]
#
# products.append("Monitor")
# print(products)
#
# products.insert(1, "Headphones")
# print(products)
#
# products.remove("Mouse")
# print(products)
#
# products.pop()
# print(products)
#
# products.sort()
# print(products)
#
# new_products = products[0:2]
# print(new_products)
#
# products.reverse()
# print(products)
#
# # --- Tuple ---
# point = (10, 20)
# x, y = point
# print(x, y)
# new_point = (42,)
# print(type(new_point))
#
# # ---Set---
# group_a = {101, 102, 103, 104}
# group_b = {103, 104, 105, 106}
# print(group_a & group_b)
# print(group_a | group_b)
# print(group_a - group_b)
# group_a.add(107)
# print(group_a)
# group_b.discard(107)
# print(group_b)
#
# # ---Dict---
# user = {
#     "id": 1,
#     "name": "Volodymyr",
#     "age": 25,
# }
#
# print(user["id"])
# # print(user["email"])
# print(user.get("email"))
# print(user.get("email", "not provided"))
# user["city"] = "Kyiv"
# user["age"] = 26
# print(user)
#
# for key, value in user.items():
#     print(key, value)
#
# extra = {
#     "role": "Backend Developer",
#     "active": True,
# }
#
# merged = user | extra
# print(merged)

# 4 task - if/else, loops
#
# from dataclasses import dataclass
#
# status = "400"
#
# match status:
#     case "200":
#         print("Success")
#     case "201":
#         print("Created")
#     case "400":
#         print("Bad request")
#     case "401":
#         print("Unauthorized")
#     case "404":
#         print("Not Found")
#     case _:
#         print("Unknown Status")
#
# event = {
#     "type": "click",
#     "x": 100,
#     "y": 200
# }
#
# # event = {
# #     "type": "key",
# #     "key": "A"
# # }
#
# def handle_event(event):
#     if not isinstance(event, dict):
#         print("Invalid event")
#         return
#
#     match event:
#         case {"type": "click", "x": x, "y": y}:
#             print(f"Click: {x}, {y}")
#         case {"type": "key", "key": key} if isinstance(key, str) and key.isalpha():
#             print(f"Key: {key}")
#         case _:
#             print("Unknown event")
#
# @dataclass
# class User:
#     username: str
#     age: int
#
# user = User("Jack", 30)
#
# match user:
#     case User(username=username, age=age) if age >= 18:
#         print(f"Age: {age}")
#     case User (username=username, age=age) if age <
#
#     18:
#         print(f"Age: {age}")
#     case _:
#         print("Invalid age")


# 5 Task - *args **kwargs
#
#
# def calculate_average(*args):
#     return sum(args) / len(args)
#
#
# def create_profile(**kwargs):
#     return kwargs
#
#
# def process_data(name, *args, **kwargs):
#     return name, args, kwargs
#
#
# print(calculate_average(2, 6, 2, 21, 5))
#
# print(create_profile(name="Alex", age=12))
#
# print(process_data("Clark", 22, 130, 70, age=12))
#
#
# # 6 task - / pos only + kw only *

#
# def create_order(user_id, /, product, *, quantity, discount=0):
#     return {
#         "user_id": user_id,
#         "product": product,
#         "quantity": quantity,
#         "discount": discount,
#     }
#
#
# print(create_order(1, "Apple", quantity=5, discount=0)) # positional only
# print(create_order(2, product="Beans", quantity=1, discount=15)) # keyword only
# # print(create_order(user_id = 3, product = "Beans", quantity=1, discount=15))
#

# def create_counter():
#     count = [0]
#
#     def increment():
#         count[0] += 1
#         return count[0]
#
#     return increment
#
#
# counter = create_counter()
#
# print(counter())  # 1
# print(counter())  # 2
# print(counter())  # 3


# def create_counter():
#     count = 0
#
#     def increment():
#         nonlocal count
#         count += 1
#         return count
#
#     return increment
#
# counter = create_counter()
#
# print(counter())  # 1
# print(counter())  # 2
# print(counter())  # 3

# def create_wallet(owner, /, *, balance=0):
#
#     def deposit(amount):
#         nonlocal balance
#
#         balance += amount
#
#         return balance
#
#     return deposit
#
#
# alex_wallet = create_wallet("Alex", balance=100)
# bob_wallet = create_wallet("Bob", balance=200)
# charlie_wallet = create_wallet("Charlie", balance=300)
#
# print(alex_wallet(50))
# print(bob_wallet(50))
# print(charlie_wallet(50))
#
#

# 7 Task - Exceptions
#
# def process_payment(amount, balance):
#     if amount <= 0:
#         raise ValueError("Amount must be positive")
#     elif amount > balance:
#         raise ValueError("Insufficient balance")
#
#     return balance - amount
#
#
# try:
#     result = process_payment(100, 500)
#     print(result)
# except ValueError as error:
#     print(error)
#
#
# try:
#     result = process_payment(600, 500)
#     print(result)
# except ValueError as error:
#     print(error)
#
#
# try:
#     result = process_payment(-50, 500)
#     print(result)
# except ValueError as error:
#     print(error)


# 8 Task - Context Manager
#
# from contextlib import contextmanager
#
# @contextmanager
# def operation():
#     print("Operation started")
#     yield
#     print("Operation finished")
#
# with operation():
#     print("Inside")
#
#
# class DatabaseConnection:
#     def __enter__(self):
#         print("Database connected")
#         return self
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         print("Database disconnected")
#
#         if exc_type is not None:
#             print(f"Error: {exc_val}")
#
#         return False
#
# with DatabaseConnection() as db:
#     print("Executing query")
