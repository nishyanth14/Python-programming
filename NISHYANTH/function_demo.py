#basic function
def greet():
    print("welcome to python functions!")

    greet()
    greet()
    greet()

    #2.greeting with name
    def greet_user(name):
        print("HELLO, ",name)

    greet_user("nax")
    greet_user("joker")
    greet_user("john")

    #3.square function
    def square(num):
        return num*num

    result = square(5)
    print("square: ", result)
    print(square(10))
    print(square(100))


 def get_max(a, b):
    if a > b:
        return a
    else:
        return b
max_value = get_max(40, 30)
print("max:", max_value)
