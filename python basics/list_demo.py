my_list = ["apple","banana","cherry"]
print(my_list)

numbers = [10,20,30,40]
print(numbers)

mixed =["Hello",99,3.14,True]
print(mixed)

empty_list = []
print(len(empty_list))

fruits = ["apple","banana","cherry","mango"]

first_item = fruits[0]
print("first item:",first_item)

third_item = fruits[2]
print("third item:",third_item)

last_item = fruits[3]
print("last item:",last_item)

last_item_alt = fruits[-1]
print("Last item using negative index:",last_item_alt)

fruits =["apple","banana","cherry","mango"]

fruits[1] = "blueberry"
print(fruits)

fruits[-1] = "kiwi"
print(fruits)

fruits[0] = ("grape")
print(fruits)


fruits = []

fruits.append("apple")
fruits.append("banana")
fruits.append("cherry")
print(fruits)

fruits.insert(1,"orenge")
print(fruits)

fruits.extend(["mango","kiwi"])
print(fruits)

colors = ["red","green","blue","yellow","purple"]
print(colors)

colors.remove("green")
print(colors)

colors.pop(2)
print(colors)

colors.pop()
print(colors)

colors.clear()
print(colors)

countries = ["india","canada","japan","brazil"]
print(countries)

for each_country in countries:
    print("i want to visit " + each_country)

for i in range(len(countries)):
    print("country at index" + str(i) + ":" + countries[i])

index = 0
while index < len(countries):
    print(countries[index])
    index += 1