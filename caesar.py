task = int(input("press 1 for encrypting and 2 for decrypting:"))
def encrypt():
   message = input("enter the message:")
   shift = int(input("enter shift:"))
   result = ""
   for char in message:
      if char.isalpha():
         if char.isupper():
            base = 65
            encrypted = (ord(char) - base + shift) % 26 + base
         elif char.islower():
            base = 97
            encrypted = (ord(char) - base + shift) % 26 + base
      else:
         encrypted = char
      result = result + chr(encrypted)
   print(result)

def decrypt():
   code = input("enter the code:")
   for shift in range(26):
      decrypted_msg =""
      for char in code:
         if char.isalpha():
            if char.isupper():
               base = 65
               decrypted = (ord(char) - base - shift) % 26 + base
            elif char.islower():
               base = 97
               decrypted = (ord(char) - base - shift) % 26 + base
         else:
            decrypted = char
         decrypted_msg = decrypted_msg + chr(decrypted)
         print(decrypted_msg)
if task == 1:
  encrypt()
elif task == 2:
  decrypt()
else:
  print("invalid input")

