# https://www.codewars.com/kata/54edbc7200b811e956000556/train/python

def count_sheeps(sheep):
    sum=0
    for i in sheep:
        if i==True:
            sum+=1
    return sum

# https://www.codewars.com/kata/53dc54212259ed3d4f00071c/train/python
def sum_array(a):
    sum=0
    for i in a:
        if i==0:
            pass
        elif i>0:
            sum+=i
    return sum
# https://www.codewars.com/kata/56676e8fabd2d1ff3000000c/train/python
def find_needle(haystack):
    return f'found the needle at position {haystack.index("needle")}'
# https://www.codewars.com/kata/57cc975ed542d3148f00015b/train/python
def check(seq, elem):
    return elem in seq
# https://www.codewars.com/kata/57a5b0dfcf1fa526bb000118/train/python
def distinct(seq):
    sum=[]
    for i in seq:
        if i not in sum:
            sum.append(i)
    return sum
# https://www.codewars.com/kata/546e2562b03326a88e000020/train/python
def square_digits(num):
    sum=""
    for i in str(num):
        sum+=str(int(i)**2)
    return int(sum)
# https://www.codewars.com/kata/52fba66badcd10859f00097e/train/python
def disemvowel(string_):
    o = ""
    volve = "aeiouAEIOU"
    for i in string_:
        if i in volve:
            pass
        else:
            o += i
    return o

# https://www.codewars.com/kata/582cb0224e56e068d800003c/train/python
def litres(time):
    return time//2

# https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
def lovefunc( flower1, flower2 ):
    if flower1%2==0 and flower2%2!=0:
        return True
    elif flower1%2!=0 and flower2%2==0:
        return True
    else:
        return False
# https://www.codewars.com/kata/5583090cbe83f4fd8c000051/train/python
def digitize(n):
    li=[]
    for i in str(n):
        li.append(int(i))
    li.reverse()
    return li

# https://www.codewars.com/kata/57356c55867b9b7a60000bd7/train/python
def basic_op(operator, value1, value2):
    if operator=="+":
        return value1 + value2
    elif operator=="-":
        return value1 - value2
    elif operator=="*":
        return value1 * value2
    elif operator=="/":
        return value1 / value2

# https://www.codewars.com/kata/57eadb7ecd143f4c9c0000a3/train/python
def abbrev_name(name):
    saxeli=name.split()
    return f"{saxeli[0][0].upper()}.{saxeli[1][0].upper()}"
# https://www.codewars.com/kata/555086d53eac039a2a000083/train/python
def lovefunc( flower1, flower2 ):
    if flower1%2==0 and flower2%2!=0:
        return True
    elif flower1%2!=0 and flower2%2==0:
        return True
    else:
        return False


# https://www.codewars.com/kata/5648b12ce68d9daa6b000099/train/python

def number(bus_stops):
    return sum(amovida - cavida for amovida, cavida in bus_stops)

# https://www.codewars.com/kata/5813d19765d81c592200001a/train/python

def dont_give_me_five(start,end):
    sum=0
    for i in range(start,end+1):
        if "5" not in str(i):
            sum+=1
    return sum


# https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python
def gimme(i):
    s=sorted(i)
    return i.index(s[1])
# https://www.codewars.com/kata/539ee3b6757843632d00026b/train/python

def capitals(word):
    li=[]
    index=0
    for i in word:
        if i==i.upper():
            li.append(index)
        index+=1
    return li

# https://www.codewars.com/kata/57cc981a58da9e302a000214/train/python

def small_enough(array, limit):
    for i in array:
        if i>limit:
            return False
        else:pass
    return True

# https://www.codewars.com/kata/52f3149496de55aded000410/train/python

def sum_digits(n):
    score=0
    for i in str(abs(n)):
        score+=int(i)
    return score

# https://www.codewars.com/kata/511f11d355fe575d2c000001/train/python

def two_oldest_ages(ages):
    ages.sort()
    return ages[-2:]

# https://www.codewars.com/kata/5a3dd29055519e23ec000074/train/python

def check_exam(arr1,arr2):
    qula=0
    for i in range(len(arr1)):
        swori=arr1[i]
        moswavle=arr2[i]
        if moswavle == "" or moswavle== " ":
            continue
        elif swori==moswavle:
            qula+=4
        else:
            qula-=1
    return max(0, qula)



# https://www.codewars.com/kata/566fc12495810954b1000030/train/python
def nb_dig(n, d):
    jami = 0
    for i in range(n + 1):
        l = str(i * i)
        jami += l.count(str(d))
        
    return jami
# https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python
def gimme(i):
    s=sorted(i)
    return i.index(s[1])
# https://www.codewars.com/kata/511f11d355fe575d2c000001/train/python
def two_oldest_ages(ages):
    ages.sort()
    return ages[-2:]
# https://www.codewars.com/kata/5b180e9fedaa564a7000009a/train/python
def solve(s):
    lo=0
    up=0
    for i in s:
        if i.isupper():
            up+=1
        else:lo+=1
    if up>lo:
        return s.upper()
    else:return s.lower()
# https://www.codewars.com/kata/54ff0d1f355cfd20e60001fc/train/python
def factorial(n):
    if n<0 or n>12:
        raise ValueError("Zalian didia!")
    if n==0:
        return 1
    sh=1
    for i in range(1,n+1):
        sh*=i
    return sh

# https://www.codewars.com/kata/514b92a657cdc65150000006/train/python
def solution(number):
    sum = 0
    for i in range(0, number):
        if i%3==0 or i%5==0:
            sum+=i
    return sum
# https://www.codewars.com/kata/5264d2b162488dc400000001/train/python
def spin_words(s):
    words = s.split()
    li= []
    for i in words:
        if len(i) >= 5:
            li.append(i[::-1])
        else:li.append(i)
    return " ".join(li)