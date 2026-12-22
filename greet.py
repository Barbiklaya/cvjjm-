def greet(name):
    if name == "":
        return "Привет, гость!"
    else:
        return "Привет, " + name + "!"


print(greet("Иван"))
print(greet(""))
