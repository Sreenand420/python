def greet():
    print("Welcome to python functions")

greet()
greet()
greet()

def greet_user(name):
    print("Hello,",name)

greet_user("ramettan")
greet_user("rajuvetten")
greet_user("salman")

def square(num):
    return num * num
result = square(6)
print("Square:",result)
print(square(10))
print(square(100))

def get_max(a ,b):
    if a>b:
        return a
    else:
        return b
max_value = get_max(40,30)
print("Maximum:", max_value)

def greet_user(name):
    print("Hello,"+ name +"!")

name = ["Alice","Bob","charlie"]
for name in name:
    greet_user(name)

def greet_default(names="Guest"):
    print("Hello,",names)

greet_default()
greet_default("ravi")

