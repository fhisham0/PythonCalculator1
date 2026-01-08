num1 = float(input("enter first number:"))
num2 = float(input("enter second number:"))
while True:
 operation = input("choose(+, -, *, /, ) or type 'exit' to exit: ")  
 if operation.lower() == "exit":
  print("exit.")
  break
 elif operation == "+":
  result = num1 + num2
 elif operation == "*" :
  result = num1 * num2
 elif operation == "-" :
  result = num1 - num2
 elif operation == "":
  result = num1 ** num2
 elif operation == "/":
  if num2 != 0:
   result = num1 / num2
  else:
   result = "error,cannot divide by zero."
 else:
  result = "invalid operation "
 print("result:", result)
