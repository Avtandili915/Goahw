
try:
    age=int(input("Enter your age: "))
    if age<0:
        raise ValueError("Asaki ver iqneba uaryofiti")
    elif age >120:
        raise ValueError("Asaki veriqneba 120ze meti")
except:
    print("Someting whent wrong")