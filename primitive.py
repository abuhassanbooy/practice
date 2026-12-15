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


result1 = count.bit_count  # method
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
