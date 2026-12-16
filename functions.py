
"""
FUNCTIONS  : 
1) define vs call 
2) parameters vs arguments
3) keyword & default arguments
4) scope

"""
print("==========define(parameter) vs call(argument)======================")
# build in function : print(), input(), type(), int(), str(), bool()
# FUNCTIONLAR ===> malum bir mantiqni ishga tushurib beruvchi kod bloklari.  (malum bir vazifani bajaruvchi kod bloklari)
# reusable code blocks ===> qayta ishlatiladigan kod bloklari

# instead of block {} in Java, Python uses indentation to define a block of code.  (Java da {} ishlatiladi, Python da esa indentation ishlatiladi)


# define (parameter):


def greet(a):   # INDENTATION GA MOS YOZAMIZ
    print(f"Qalaysiz?", a)


def greeting(b):
    print("greeting ishga tushdi ")
    return f"Salom , {b} siz greeting funksiyasini chaqirdingiz"


# call :(argument) execute the function ===>
greet("BEN")

result1 = greet("Martin")
# None.  return qilinmaganligi uchun None qaytaradi.
print("result1:", result1)
result2 = greeting("John")
print("result2:", result2)


print("==========keyword & default arguments======================")
# define :


def give_greet(name, age=18):  # default argument berdik .
    print("give_greet ishga tushdi ")
    return f"Salom , {name} siz {age} yoshdasiz"


# call :
# keywordlar : boshqa odam bizning kodimizni oqiganda tushunishi uchun ishlatiladi.
result3 = give_greet(name="Justin", age=28)
print("result3:", result3)

result4 = give_greet(name="Justin")  # default argument ishladi. age=18
print("result4:", result4)


print("==========scope======================")
b = 100  # 4) oxiridan bu yerdan qidirradi. global scope
# define :


def calculate(a, b):  # 2)
    c = a * b  # 1)
    print(f"cning qiymati: {c}")


# call :
calculate(5, 50)  # 3)
