#return operation chosen by the user
def operation():
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    while True:
       try:
        operation = int(input("Choose operation(1-4):"))
        if operation in [1,2,3,4]:
           return operation
        else:
          print("Please enter a number between 1 and 4.")
       
       except ValueError:
          print("Invalid input. Please enter a number.")

#allows to input any number of values to be operated on
def get_num():
    num = []
    print("Enter numbers to be operated and finally press enter:")
    while True:
        value = input()
        if value == "":
           break

        try:
           num.append(float(value))
        except ValueError:
          print("Must be a number")
    return num

#addition method
def add(arr):
   result = sum(arr)
   return result

#subtraction method
def sub(arr):
   result = arr[0]
   for i in arr[1:]:
      result -= i
   return result

#multiplication method
def mult(arr):
   result = arr[0]
   for i in arr[1:]:
      result *= i
   return result

#division method
def div(arr):
   result = arr[0]
   for i in arr[1:]:
      result /= i
   return result

def main():
   op = operation()
   nums = get_num()

   if op == 1:
      print(f"Addition = {add(nums):.2f}")
   elif op == 2:
      print(f"Subtraction = {sub(nums):.2f}")
   elif op == 3:
      print(f"Multiplication = {mult(nums):.2f}")
   elif op == 4:
      print(f"Division = {div(nums):.2f}")

main()


