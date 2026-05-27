#basic exception
# try:
#     num = int(input("Enter a number: "))
#     result = 10 / num
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Error: You cannot divide by zero.")
# except ValueError:
#     print("Error: Please enter a valid integer.")
# else:
#     print("No exceptions occurred!")
# finally:
#     print("This block always executes (cleanup code).")



#file handling
# try:
#     file = open("example.txt", "r")
#     content = file.read()
#     print(content)
# except FileNotFoundError:
#     print("Error: File not found.")
# finally:
#     try:
#         file.close()
#     except NameError:
#         print("File was never opened.")


#handling multiple exceptions
# try:
#     a = int(input("Enter first number: "))
#     b = int(input("Enter second number: "))
#     result = a / b
#     print("Result:", result)
# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")
# except ValueError:
#     print("Error: Invalid input. Please enter numbers only.")


#index error in list access
# try:
#     items = [10, 20, 30]
#     index = int(input("Enter index to access: "))
#     print("Item:", items[index])
# except IndexError:
#     print("Error: Index out of range.")
# except ValueError:
#     print("Error: Please enter a valid integer.")


#dictionary key error
try:
    person = {"name": "Alice", "age": 30}
    print("City:", person["city"])
except KeyError:
    print("Error: Key not found in the dictionary.")
