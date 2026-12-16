print("==========number======================")
# In Java , variable is name of storage location (malumot manzili nomlanishi)
# in Python, variable is a name that refers to an object (Python da variable bu objectga ishora qiluvchi nomdir)
# python===reference

count = 100
count_type = type(count)
# count: 100 count_type: <class 'int'>
print("count:", count, "count_type:", count_type)

# format string === nodejsda super sting bilan bir xil
print(f"count: {count} and count_type: {count_type}")


result1 = count.bit_count()  # method
result2 = count.numerator  # state
print("result1:", result1, "result2:", result2)


print("==========string======================")

# Methods : upper(), title(), lower(), , join(), replace()


course = "AI Python fullstack"
result = type(course)
# course: AI Python fullstack and result: <class 'str'>
print(f"the result (1): {result}")
result = course.title()  # method
print(f"the result(2) is : {result}")  # method

result = course.upper()  # method
print(f"the result(3) is : {result}")  # method

result = course.replace("Python", "Nodejs")  # method.    ozgartirmaydi .
print(f"the result(4) is : {result}")  # method
# original value is not changed.  ozgarish originalga ta'sir qilmaydi.
print(course)


print("==========boolean======================")
# function: bool() , type(),  int(), str()
y = input("Yning qiymatini kiriting: ")
print("y:", y)

result = y.isnumeric()  # son kiritildimi ?
print(f"The input is numeric: {result}")  # method True


# TRYTHY VS FOLSY :
# TRUTH values: 1, 2, 3, "Hello", [1, 2, 3], (1, 2), {1, 2}, {"key": "value"}, True
# FALSY values: 0, "", [], (), {}, None, False

test_falsy = "" or False or 0 or [] or () or {}  # FALSY values
# agar bular ichida bitta ham TRUTHY bo'lsa, natija TRUTHY bo'ladi. Aks holda FALSY bo'ladi.
print("The falsy value:", bool(test_falsy))  # False

test_truthy = "mit"
print("The truthy value:", bool(test_truthy))  # True
