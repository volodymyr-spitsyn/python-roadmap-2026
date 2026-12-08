# 1 task
text = "  Python Backend Developer  "

result = len(text)
print(result)

upper_text = text.upper()
print(upper_text)

lower_text = text.lower()
print(lower_text)

new_text = text.replace(" ", "")
print(new_text)

replace_text = text.replace("Backend", "AI")
print(replace_text)

split_text = text.split()
print(split_text)

text_join = "-".join(text)
print(text_join)


# 2 task
name = "Volodymyr"
age = 25
balance = 1234.56789

print(f"My {name} is and I am {age} years old")

print(f"{name=}, {age=}")

print(f"{balance:2.f}")

print(f"{balance:12.2f}")

print(f"{balance:_>10.2f}")

number = 255

print(f"{number:#x}")
