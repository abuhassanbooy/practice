"""
OBJECTS : 
(1) what is object in python
(2) Iterrable objects & range() function
(3) dictionary
(4) error handling sysytem


"""
import array  # array package ni import qilamiz. package yoki module deb nomlashimiz mumkin.
import math  # math package ni import qilamiz.
# math package dan ceil va asin methodni import qilamiz.
from math import ceil, asin
print("==========what is object in python======================")
# object ==> malum bir maqsadda yartilgan ozining bir qator state va methodlari bor bolgan data type hisoblanadi.
# object ==> has state and method properties. Inson -bu object , uning ismi/yoshi... --bu state, uning harakati --method.  (objectning state va methodlari bor)
# in Python, everything is an object. (Python da hamma narsa object hisoblanadi)

# <class 'str'>. classdan olingan instance hisoblanadi.  (classdan olingan object)
print(type("Hello World"))
print(type(34))  # <class 'int'>
print(type(True))  # <class 'bool'>
print(type(array))  # <class 'module'>
print(type(math))  # <class 'module'>

result5 = math.ceil(98.7)  # call:  (math package dan method chaqirish)
print("result5:", result5)  # 99.  ceil method yuqoriga qarab yaxlitlaydi.
result6 = asin(0.5)  # call:  (math package dan method chaqirish)
# asin method 0.5 ning arcsin qiymatini qaytaradi.  0.5 ning arcsin qiymati 0.5235987755982989 radian.
print("result6:", result6)

# PARADIGM : object oriented programming (OOP) (objectga yo'naltirilgan dasturlash) & functional programming (FP) (funksiyaga yo'naltirilgan dasturlash)
# OOP 4 ta asosiy conceptsga ega : encapsulation, abstraction, inheritance, polymorphism
# inheritance : ota classdan vorislik olish.  polymorphism : bir xil nomdagi methodlar turli classlarda turlicha ishlaydi.  encapsulation : objectning state va methodlarini himoya qilish.  abstraction : murakkablikni yashirish.


print("================ Error handling system ==================")
car_dict = dict(name="Toyota ", year=2026, electric=True)
try:
    print("Bu yerdan otdi. ")

    a = car_dict.speed
    result = car_dict["origin"]
    print("natija:", result)
# except KeyError as err:
   # print(f"NO origin state property, topilgan xato :{err} dir ")
# except AttributeError as err:
   # print("attribute yoq :", err)
except Exception as err:
    print("No origin propery found : ", err)

else:
    print("Executed successfully, elseni try xatosiz ishlasa berishimiz mumkin. ")
finally:
    print("xato bolsa ham  togri bolsa ham yozsak boladi finallyni ")
