# name = "Hasan"
# age = 40
# print(name)
# print(age)
# a = "I will go home"
# b = 40

# letter or _ (underscore)
# Never start with number
# no special charecter
# Case Senstive 

# name = "hasan" # Correct
# _name = "Hasan" # Correct
# name2 = "Hasan"
# my_name = "Hasan"

# MyName = 1
# myName = 2
# Myname = 3

# x, y, z = "Orange", "Banana", "Cherry"
# print(x, y, z)

# a = b = c = 10
# print(a, b, c)

# name = "Hasan"
# city = "Dhaka"
# print(name, city)
# z = "World"
# print("Hello" + z)

# print()


# name = "Rahim"
# city = "Dhaka"
# print(name, city)
# print("Hello " + name )

# print(name, end="")
# print(city)
# print('10', '11', '2026', sep="/")

x = "awesome"

# def myfunc():
#     b = "test for global"
#     print("Python is " + x)


def myfunc():
    global x
    x = "Very Good"

myfunc()
print(x)