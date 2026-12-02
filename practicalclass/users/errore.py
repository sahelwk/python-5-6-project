try:
    number = int(input("Enter then number : "))
    result = 10 / number
    print(result)

# except ZeroDivisionError :
#     print("Cannot divide by zero")
# except ValueError :
#     print("Cannot divide by string value")

except Exception as e:
    print("Error:", e)

finally: 
    print("finally runned")