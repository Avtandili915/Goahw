# def welcome():

#     def hello():
#         print("Hello!")

#     hello()


# welcome()


# def welcome():

#     def hello():
#         print("Hello Avtandil!")

#     def goodbye():
#         print("Goodbye Avtandil!")

#     hello()
#     goodbye()


# welcome()

# def welcome():

#     def hello():
#         print("Hello Avtandil!")

#     def bye():
#         print("Bye Avtandil")

#     hello()
#     bye()


# welcome()


# def bye():
#     print("Bye Avtandil!")


# def welcome(func):
#     func()

# welcome(bye)


# def hello():
#     print("Hello Avtandil!")
#     hello()


# def bye():
#     print("Bye Avtandil!")
#     bye()

# def welcome(func):
#     func()


# welcome(hello)
# welcome(bye)

# def hello():
#     print("Hello Avtandil!")


# def bye():
#     print("Bye Avtandil!")


# def welcome(func):
#     func()


# welcome(hello)
# welcome(bye)




# def decorator(func):

#     def wrapper():
#         print("დაწყება")

#         func()

#         print("დასრულება")

#     return wrapper


# def hello():
#     print("Hello Avtandil!")


# new_hello = decorator(hello)

# new_hello()








def dec(func):
    def wrapper():
        print("Start")

        func()

        print("End")
    return wrapper

def hello():
    print("Hello Avtandil!")

new_h=dec(hello)
new_h()