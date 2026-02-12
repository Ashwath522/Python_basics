# 1) BASIC INPUT
name = input("Enter your name: ")
print("Hello,", name)

# 2) TAKING INTEGER INPUT
age = int(input("Enter your age: "))
print("You are", age, "years old.")

# 3) TAKING FLOAT INPUT
price = float(input("Enter price: "))
print("Final Price =", price)

# 4) TAKING MULTIPLE INPUTS IN ONE LINE (split)
a, b = map(int, input("Enter two numbers: ").split())
print(a + b)
x, y, z = map(float, input("Enter three decimals: ").split())
print(x, y, z)

# 5) TAKING LIST INPUT
nums = list(map(int, input("Enter numbers: ").split()))
print(nums)
words = input("Enter words: ").split()
print(words)

# 6) TAKING COMMA-SEPARATED INPUT
data = input("Enter values: ").split(",")
print(data)

# 7) ADVANCED: EVAL() FUNCTION
x = eval("10 + 20")
print(x)  # Output: 30
expr = input("Enter expression (ex: 10+5*2): ")
result = eval(expr)
print("Result =", result)
lst = eval(input("Enter a list: "))
print(lst)

# 8) USING input() WITH CONDITIONALS
name = input("Enter name: ")
if name == "admin":
    print("Welcome Admin!")
else:
    print("Hello User!")

# 9) USING strip(), lstrip(), rstrip()
text = "   hello world   "
print(text.strip())   # "hello world"
print(text.lstrip())  # "hello world   "
print(text.rstrip())  # "   hello world"

# 10) STRING INPUT CLEANING
s = input("Enter text: ").lower()
print("Cleaned text =", s)

# 11) JOIN FUNCTION (opposite of split)
words = ["Python", "is", "awesome"]
sentence = " ".join(words)
print(sentence)

# 12) REPLACE FUNCTION
text = "I like Java"
text = text.replace("Java", "Python")
print(text)

# 13) CHECK FUNCTIONS (isnumeric, isalpha, isalnum)
s = input("Enter string: ")
print(s.isalpha())   # a-z only
print(s.isnumeric()) # 0-9 only
print(s.isalnum())   # a-z + 0-9

# 14) FULL PROGRAM USING EVERYTHING
name = input("Enter your name: ").title()
marks = list(map(int, input("Enter marks: ").split()))
average = sum(marks) / len(marks)
print("Student:", name)
print("Marks:", marks)
print("Average =", average)