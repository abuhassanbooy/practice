print("=================Iterable objects & range")
# iterable objects > takrorlanish hususiyatiga ega bolgan objectlar .
# iterable object: string , dict, tuple , list , range, map, filter .

range_obj = range(3)
print("range_objning qiymati:", range_obj)
text = "Hasanboy"
for letter in text:
    print(f"the letter:{letter}")
    for ele in range_obj:
        print(f"the element:{ele}")


print("================ DICTIONARY =====================")
# DICTIONARY => is json object .
person = {"name": "Justin", "age": 25, "single": True}
person_obj = dict(name="Justin", age=25, single=True)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")


"""
# agar bizga bironta state kerak boladigan bolsa :
m = person_obj["name"]
print(f"Kerakli ism :{m}")

"""

# stateni GET orqali olish :
m = person_obj.get("name")
k = person_obj.get("hobby")
# hozir bizda balance yoq va none emas , 0 deb chiqar deyapmz.
balance = person_obj.get("balance", 0)


print(f"Kerakli ism(get orqali): {m}")

print(f"Hobbyni chiqarib ber(alida hobby yoq): {k}")
# none , chunki hobby yoq.
print(f"Balance ni chiqarib ber:{balance}")


# DELETE QILISH :
del person_obj["name"]
for key in person_obj:
    print(f"Ism ochib ketdi: {key}")


# DICTIONARYNI ITERABLE OBJECT ekanini bildiruvchi :
for key in person_obj:
    print(f"Personning Keylari: {key}")


# statening valuelarini olish uchun :
for key in person_obj:
    print(f"Keylari:{key} va uning valuesi: {person_obj[key]}")
    print(f"Keylari 2 : {key} va valuesi2: {person_obj.get(key)}")
