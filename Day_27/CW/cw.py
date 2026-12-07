# 1) შექმენით მასივი სადაც შეინახავთ
# მინიმუმ 10 რიცხვს, თქვენი დავალებაა, 
# რომ ამ მასივში ყველა რიცხვი გაამრავლოთ ორზე, შემდგომ გაფილტროთ მასივი და დატოვოთ 
# მხოლოდ კენტი რიცხვები. (გამოიყენეთ map და filter)
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = list(filter(lambda x: x % 2 == 0, map(lambda x: x * 2, numbers)))
print(even)
odd= list(filter(lambda x: x % 2 != 0, map(lambda x: x ** 2, numbers)))
print(odd)
# 2) მოიყვანეთ kwargs-ის და args-ის გამოყენების მაგალითები.

def sum_all(*args):
    print(args)
    return sum(args)

print(sum_all(1, 2, 3, 4, 5))


def hello(name, age, **kwargs):
    print(f"Name: {name}, Age: {age}")
    print(kwargs)
hello("Avto", 17, city="Abasha", profession="IT")