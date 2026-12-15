message = "Python: Hamma narsa object hisoblanadi."
print(message)
result = type(message)
print(result)  # class 'str'


"""
     hohlagan narsani yozish mumkin . 
     # DUNDER --- DOUBLE UNDER SCORE . Pythonda har bir narsa dunder variablelar yoki maxsus metodlar orqali ishlaydi. 
     # Dunder variablelar va metodlar ikkita pastki chiziq bilan boshlanadi va tugaydi. Masalan: __init__, __str__.

     
  In Python there Builtin tools for working with objects:
  1) type() - returns the type of an object : int, str, list, dict, etc.
  2) function   ---- print(), len(), sum(), max(), min(), sorted(), etc.
  3) constans --- True, False, None

    """

# pythonda toollar royhatini olish uchun quyidagi kodni ishlatish mumkin:

print(dir(__builtins__))  # bu kod pythonda mavjud bo'lgan barcha toollar
