task = int(input("press for encrypting and press 2 for decrypting:"))
def encrypt():
   message = input("enter the message:")
   rail = int(input("enter number of rails:"))
   fence = [""]*rail
   direction = 1
   current_rail = 0
   for char in message:
      if char.isalpha():
         fence[current_rail] += char
         if current_rail == rail - 1:
            direction = -1
         elif current_rail == 0:
            direction = 1
         current_rail += direction
   code = "".join(fence)
   print(code)
def decrypt():
   code = input("enter the code:")
   rail = int(input("enter number of rails:"))
   direction = 1
   row = 0
   n = len(code)
   matrix = [[' ' for col in range(n)] for row in range(rail)]
   for col in range(n):
      matrix[row][col] = "*"
      if row == rail-1:
         direction = -1
      elif row == 0:
           direction = 1
      row += direction

   index = 0
   for x in range(rail):
      for y in range(n):
         if matrix[x][y] == "*" and index < n:
            matrix[x][y] = code[index]
            index += 1

   message = []
   row = 0
   direction = 1
   for col in range(n):
      message.append(matrix[row][col])
      if row == rail-1:
         direction = -1
      elif row == 0:
         direction = 1
      row += direction
   print("".join(message))

if task == 1:
   encrypt()
elif task == 2:
   decrypt()
else:
   print("invalid input")

