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


# 3 task - Collections
products = ["Laptop", "Mouse", "Keyboard"]

products.append("Monitor")
print(products)

products.insert(1, "Headphones")
print(products)

products.remove("Mouse")
print(products)

products.pop()
print(products)

products.sort()
print(products)

new_products = products[0:2]
print(new_products)

products.reverse()
print(products)

# --- Tuple ---
point = (10, 20)
x, y = point
print(x, y)
new_point = (42,)
print(type(new_point))

# ---Set---
group_a = {101, 102, 103, 104}
group_b = {103, 104, 105, 106}
print(group_a & group_b)
print(group_a | group_b)
print(group_a - group_b)
group_a.add(107)
print(group_a)
group_b.discard(107)
print(group_b)

# ---Dict---
user = {
    "id": 1,
    "name": "Volodymyr",
    "age": 25,
}

print(user["id"])
# print(user["email"])
print(user.get("email"))
print(user.get("email", "not provided"))
user["city"] = "Kyiv"
user["age"] = 26
print(user)

for key, value in user.items():
    print(key, value)

extra = {
    "role": "Backend Developer",
    "active": True,
}

merged = user | extra
print(merged)
