# ცვლადები (Variables)-ცვლადი ინახავს რაიმე მნიშვნელობას.
name = "Avtandil"
age = 17

print(name)
print(age)

# ფუნქცია (Function)-ფუნქცია არის კოდის ნაწილი, რომელსაც კონკრეტული მოქმედების შესრულება შეუძლია.

def hello():
    print("Hello!")

hello()


# input() და output-input() მომხმარებლისგან ინფორმაციის მისაღებად 
# გამოიყენება, print() კი ინფორმაციის გამოსატანად.

name = input("Enter your name: ")
print("Hello", name)


# type-ამოწმებს მონაცემთა ტიპს

print(type(17))
print(type("Avto"))
print(type(172.2))


# int, str, float
# მონაცემთა ტიპებია:
# - int — მთელი რიცხვი.
# - str — ტექსტი.
# - float — ათწილადი რიცხვი.

age = 17
name = "Avtandil"
height = 1.75

print(type(age))
print(type(name))
print(type(height))

# bool-ლოგიკური მონაცემთა ტიპი, რომელსაც ორი მნიშვნელობა აქვს: True და False.

# პირობა	             შედეგი
# True and True	         True
# True and False	     False
# False and True	     False
# False and False	     False


# პირობა	        შედეგი
# True or True	    True
# True or False	    True
# False or True	    True
# False or False	False


# პირობა	    შედეგი
# not True	    False
# not False	    True


is_student = True

print(is_student)

# შედარების ოპერატორები
# ორი მნიშვნელობის შესადარებლად გამოიყენება.
# - == ტოლია
# - != არ არის ტოლი
# - > მეტია
# - < ნაკლებია
# - >= მეტია ან ტოლია
# - <= ნაკლებია ან ტოლია

a = 10
b = 5

print(a > b)  # True

# and, or, not
# ლოგიკური ოპერატორებია.
# - and — ორივე პირობა უნდა იყოს სწორი.
# - or — ერთ-ერთი პირობა მაინც უნდა იყოს სწორი.
# - not — აბრუნებს საპირისპირო მნიშვნელობას.

age = 17

print(age > 10 and age < 20)
print(age > 18 or age == 17)
print(not age > 18)


# if, elif, else-პირობების შესამოწმებლად გამოიყენება.
age = 17

if age >= 18:
    print("Adult")
elif age >= 13:
    print("Teenager")
else:
    print("Child")


# while-ციკლია, რომელიც კოდს იმეორებს მანამ, სანამ პირობა ჭეშმარიტია.

i = 1

while i <= 5:
    print(i)
    i += 1

# for i in-ციკლია, რომელიც გადაცემულ ელემენტებს სათითაოდ გადაუვლის.
# range-ქმნის დიაპაზონს
for i in range(5):
    print(i)

# len()-აბრუნებს ელემენტების რაოდენობას ან ტექსტის სიგრძეს.
name = "Avtandil"

print(len(name))  # 8

# li[]-სიის (List) შესაქმნელად გამოიყენება. სია ინახავს რამდენიმე ელემენტს.

# append() — ელემენტის ბოლოში დამატება.
# insert() — კონკრეტულ ინდექსზე დამატება.
# remove() — ელემენტის წაშლა მნიშვნელობით.
# pop() — ელემენტის წაშლა ინდექსით და დაბრუნება.
# clear() — სიის გასუფთავება.
# sort() — დალაგება.
# reverse() — შებრუნება.
# copy() — ასლის შექმნა.
# index() — ელემენტის ინდექსის პოვნა.
# count() — ელემენტის რაოდენობის დათვლა.
# extend() — სხვა სიის ელემენტების დამატება.

li = [10, 20, 30, 40]

print(li)

# Indexing-ინდექსით კონკრეტული ელემენტის მიღებაა. ინდექსების ათვლა იწყება 0-დან.

# [0] — პირველი ელემენტი.
# [-1] — ბოლო ელემენტი.
# [1] — მეორე ელემენტი.
# index() — მნიშვნელობის ინდექსის პოვნა.


li = [10, 20, 30, 40]

print(li[0])  # 10
print(li[2])  # 30

# Slicing-სიის ან ტექსტის ნაწილის ამოღებაა.

# [start:end] — ნაწილის ამოღება.
# [start:end:step] — ნაბიჯით ამოღება.
# [::-1] — შებრუნება.
# [:3] — პირველი სამი ელემენტი.
# [2:] — მეორე ინდექსიდან ბოლომდე.

li = [10, 20, 30, 40, 50]

print(li[1:4])  # [20, 30, 40]

# Tuple-მსგავსია List-ის, მაგრამ შექმნის შემდეგ მისი ელემენტების შეცვლა შეუძლებელია.

# count() — ელემენტის რაოდენობა.
# index() — ელემენტის ინდექსის პოვნა.
# len() — ელემენტების რაოდენობა.

numbers = (10, 20, 30)

print(numbers[0])


# Set-ინახავს უნიკალურ ელემენტებს, ანუ დუბლირებულ მნიშვნელობებს არ ტოვებს.

# add() — ელემენტის დამატება.
# remove() — ელემენტის წაშლა (თუ არ არსებობს, შეცდომას იძლევა).
# discard() — ელემენტის წაშლა (თუ არ არსებობს, შეცდომას არ იძლევა).
# pop() — შემთხვევითი ელემენტის ამოღება.
# clear() — გასუფთავება.
# union() — გაერთიანება.
# intersection() — საერთო ელემენტები.
# difference() — განსხვავებული ელემენტები.
# update() — სხვა ელემენტების დამატება.

numbers = {1, 2, 2, 3, 3}

print(numbers)  # {1, 2, 3}

# Dictionaries-ინახავს ინფორმაციას key: value პრინციპით.

# keys() — გასაღებების მიღება.
# values() — მნიშვნელობების მიღება.
# items() — გასაღებისა და მნიშვნელობის წყვილები.
# get() — მნიშვნელობის მიღება.
# update() — განახლება.
# pop() — ელემენტის წაშლა.
# popitem() — ბოლო დამატებული წყვილის წაშლა.
# clear() — გასუფთავება.
# copy() — ასლის შექმნა.
# setdefault() — გასაღების შექმნა, თუ ის არ არსებობს.


student = {
    # Key :  Value
    "name": "Avtandil",
    "age": 17
}

print(student["name"])


# def-ფუნქციის შესაქმნელად გამოიყენება.
def add(a, b):
    return a + b

print(add(5, 3))  # 8


# Decorators — დეკორატორი ფუნქციას დამატებით მოქმედებას უმატებს.
# @decorator სინტაქსი ფუნქციას დეკორატორში ატარებს.

def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorator
def greet():
    print("Hello, Avtandil!")

greet()


# ფუნქცია	        დანიშნულება

# abs()	            რიცხვის მოდული

x = -15
print(abs(x))

# round()	        დამრგვალება

x = 5.678
print(round(x, 2))

# pow()	            ხარისხში აყვანა

print(pow(2, 3))

# sum()	            ჯამის გამოთვლა

numbers = [10, 20, 30]
print(sum(numbers))

# sorted()	        დალაგებული სიის მიღება

numbers = [5, 2, 8, 1, 3]
print(sorted(numbers))

# reversed()	    შებრუნებული მიმდევრობა

numbers = [1, 2, 3, 4]
print(list(reversed(numbers)))

# enumerate()	    ინდექსი და ელემენტი

names = ["Gio", "Nika", "Avto"]

for i, name in enumerate(names):
    print(i, name)
# შედეგი
# 0 Gio
# 1 Nika
# 2 Avto


# zip()	            რამდენიმე მიმდევრობის დაწყვილება

names = ["Gio", "Nika"]
ages = [17, 18]

for name, age in zip(names, ages):
    print(name, age)

# შედეგი
# Gio 17
# Nika 18

# any()	            არის თუ არა ერთი მაინც True

numbers = [False, False, True]

print(any(numbers))

# all()	            ყველა ელემენტი True არის თუ არა

numbers = [True, True, True]

print(all(numbers))


# upper() — ყველა ასოს დიდ ასოდ გადაქცევა

text = "hello world"
print(text.upper())

# lower() — ყველა ასოს პატარა ასოდ გადაქცევა

text = "HELLO WORLD"
print(text.lower())

# capitalize() — პირველი ასოს დიდ ასოდ გადაქცევა

text = "hello world"
print(text.capitalize())

# title() — თითოეული სიტყვის პირველი ასოს გადიდება

text = "hello world"
print(text.title())

# swapcase() — დიდი ასოების პატარად და პატარების დიდად გადაქცევა

text = "HeLLo"
print(text.swapcase())

# strip() — დასაწყისში და ბოლოში არსებული გამოტოვებების მოშორება

text = "  hello  "
print(text.strip())

# lstrip() — მარცხენა მხარეს არსებული გამოტოვებების მოშორება

text = "  hello  "
print(text.lstrip())

# rstrip() — მარჯვენა მხარეს არსებული გამოტოვებების მოშორება

text = "  hello  "
print(text.rstrip())

# split() — ტექსტის სიად დაყოფა

text = "apple banana orange"
print(text.split())

# join() — სიის ელემენტების ტექსტად გაერთიანება

words = ["Hello", "World"]
print(" ".join(words))

# replace() — ტექსტის ნაწილის შეცვლა

text = "I like Python"
print(text.replace("Python", "Java"))

# find() — ტექსტში სიტყვის ან სიმბოლოს პოვნა

text = "Hello World"
print(text.find("World"))

# count() — სიმბოლოს ან სიტყვის რაოდენობის დათვლა

text = "banana"
print(text.count("a"))

# startswith() — ამოწმებს, იწყება თუ არა ტექსტი კონკრეტული სიტყვით

text = "Python is easy"
print(text.startswith("Python"))

# endswith() — ამოწმებს, მთავრდება თუ არა ტექსტი კონკრეტული სიტყვით

text = "Hello World"
print(text.endswith("World"))

# isupper() — ამოწმებს, ყველა ასო დიდია თუ არა

text = "HELLO"
print(text.isupper())

# islower() — ამოწმებს, ყველა ასო პატარაა თუ არა

text = "hello"
print(text.islower())

# isdigit() — ამოწმებს, შეიცავს თუ არა მხოლოდ ციფრებს

text = "12345"
print(text.isdigit())

# isalpha() — ამოწმებს, შეიცავს თუ არა მხოლოდ ასოებს

text = "Python"
print(text.isalpha())

# isalnum() — ამოწმებს, შეიცავს თუ არა მხოლოდ ასოებსა და ციფრებს

text = "Python123"
print(text.isalnum())

# isspace() — ამოწმებს, შედგება თუ არა ტექსტი მხოლოდ გამოტოვებებისგან

text = "   "
print(text.isspace())

# zfill() — ტექსტის მარცხნივ ნულების დამატება

number = "25"
print(number.zfill(5))

# center() — ტექსტის შუაში განთავსება

text = "Hi"
print(text.center(10, "-"))





# Python — თემების სარჩევი


# №	თემა	                              Line

# 1	    Variables — ცვლადები	         1–6
# 2	    Function — ფუნქცია (hello)	      8–13
# 3	    input() და output	              16–20
# 4	    type()	                          23–26
# 5	    int, str, float	                  30–42
# 6	    bool და ჭეშმარიტების ცხრილები	 44–67
# 7	    შედარების ოპერატორები	         69–81
# 8	    and, or, not	                  83–93
# 9	    if, elif, else	                  96–104
# 10	while	                          107–113
# 11	for i in, range()	              115–118
# 12	len()	                          120–123
# 13	List — სია და მისი მეთოდები	     125–141
# 14	Indexing — ინდექსაცია	          143–153
# 15	Slicing — ნაწილის ამოღება	      156–166
# 16	Tuple	                          168–176
# 17	Set	                              179–193
# 18	Dictionary	                      195–215
# 19	def, return, add()	              218–222
# 20    Decorators — დეკორატორები        225–239
# 21	abs()	                          244–247
# 22	round()	                          249–252
# 23	pow()	                          254–256
# 24	sum()	                          258–261
# 25	sorted()	                      263–266
# 26	reversed()	                      268–271
# 27	enumerate()	                      273–282
# 28	zip()	                          285–295
# 29	any()	                          297–301
# 30	all()	                          303–307
# 31	upper()	                          310–313
# 32	lower()	                          315–318
# 33	capitalize()	                  320–323
# 34	title()	                          325–328
# 35	swapcase()	                      330–333
# 36	strip()	                          335–338
# 37	lstrip()	                      340–343
# 38	rstrip()	                      345–348
# 39	split()	                          350–353
# 40	join()	                          355–358
# 41	replace()	                      360–363
# 42	find()	                          365–368
# 43	count()	                          370–373
# 44	startswith()	                  375–378
# 45	endswith()	                      380–383
# 46	isupper()	                      385–388
# 47	islower()	                      390–393
# 48	isdigit()	                      395–398
# 49	isalpha()	                      400–403
# 50	isalnum()	                      405–408
# 51	isspace()	                      410–413
# 52	zfill()	                          415–418
# 53	center()	                      420–423
