"""
CLASS : 
1) what is the class 
2) ordinary vs static properties 
3) special methods 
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
