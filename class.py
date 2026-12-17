"""
CLASS : 
1) what is the class 
2) ordinary vs static properties 
3) special or magic  methods (maxsus methodlar )
"""
print("======== what is classs =================")

# classlar ==> object yasash uchun yaratilgan shablon hisoblanadi.
# structure ===> state-constructor---method.


class Person():
    # state
    message = "static state property"
    # constructor

    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says:How do you do ")

    def say_age(self):
        print(f"{self.name} says I am {self.age} ")

    # static method qilish uchun : class dekoratorlar :
    @classmethod
    def explain(cls):
        print("bizning clasimiz static method ishga tushdi . ")


person1 = Person("Justin", 25)
person2 = Person("martin", 37)
person3 = Person("john", 28)

# state orqali chaqirish
print("person1.name:", person1.name)

# method orqali chaqirish
person1.introduce()
person3.say_age()


print("=========== ORDINARY VS STATIC PROPERTIES")
# static property ==> classni ozi bilan keladigan propertilar.

new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()


print("=========== special or magic methods ================")

# Python's most common spechial methods :
# __init__ , __new__, __srt__, __call__, __getitem__, __eq__, __len__ ...


class Car():
    # state :
    description = "Bu class mashinalar quradi . "

    # contructor
    def __new__(cls, *args):
        print("#### __new___ #####")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method :
    def start_engine(self):
        print(f"{self.name} rusumli mashina motori ot oldi . !")

    def stop_engine(self):

        print(f"{self.name} rusumli mashina motori ochdi . !")

    def __str__(self):
        return f"The car name : {self.name} was produced in {self.year} year"

    def __call__(self, *args, **kwds):
        print("Bizning object functiondek call boldi. ")
        return True


my_car = Car("Bmw", 2025)

my_car.start_engine()
my_car.stop_engine()

your_car = Car("Jiguli", 2026)
print(your_car)
# your_car.stop_engine()
# your_car.start_engine()

javob = your_car()  # call boldi
print("javob=", javob)
