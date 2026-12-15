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
