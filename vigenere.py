task = int(input("press 1 for encrption or press 2 for decrption:"))
def encrypt():
   message = input ("enter the messge:")
   key = input("enter the key:")
   code = ""
   key_index = 0
   for char in message:
      if char.isalpha():
         shift = ord(key[key_index % len(key)].lower())-97
         if char.isupper():
            base = 65
            encrypted = chr((ord(char) - base + shift) % 26 + base)
         elif char.islower():
            base = 97
            encrypted = chr((ord(char) - base + shift) % 26 + base)
         keyy_index += 1
      else:
         encrypted = char
      code += encrypted
   print(code)


def decrypt():
   code = input("enter the code:")
   key = input("enter the key:")
   message = ""
   key_index = 0
   for char in code:
      if char.isalpha():
         shift = ord(key[key_index % len(key)].lower())-97
         if char.isupper():
            base = 65
            decrypted = chr((ord(char) - base - shift) % 26 + base)
         elif char.islower():
            base = 97
            decrypted = chr((ord(char) - base - shift) % 26 + base)
         key_index += 1
      else:
         decrypted = char
      message += decrypted
   print(message)

if task == 1:
   encrypt()
elif task == 2:
   decrypt()
else:
   print("invalid input")
