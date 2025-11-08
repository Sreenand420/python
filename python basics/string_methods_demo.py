original = "Hello World"
lowered = original.lower()
print("Lowercase:",lowered)
uppered = original.upper()
print("uppercase:",uppered)
messy = " Python "
cleaned = messy.strip()
print("After strip:",cleaned)
text = "Java is powerful"
updated = text.replace("Java","Python")
print("After replace:",updated)
sentence = "Python is easy to learn"
words = sentence.split()
print("Split result:",words)
text = "Learning Python is fun"
position = text.find("Python")
print("Found at index:", position)
heading = "Welcome to Python programming"
formatted = heading.title()
print("Title case:", formatted)
msg = "hello WORLD"
cleaned = msg.capitalize()
print("capitalize:",cleaned)
greeting = "Hello everyone"
print(greeting.startswith("Hello"))
print(greeting.startswith("Hi"))
print(greeting.endswith("everyone"))
print(greeting.startswith("Hello"))
sentence = "Python is easy.Python is powerful. Python is popular."
count = sentence.count("Python")
print("total count:",count)
name = "Python"
print(name.isalpha())
mixed = "Python3"
print(mixed.isalpha())
num = "2025"
print(num.isdigit())
bad_input ="year2025"
print(bad_input.isdigit())
code = "abc123"
print(code.isalnum())
value = "abc 123"
print(value.isalnum())
word = ["Python","is","awesome"]
result = " ".join(word)
print(result)