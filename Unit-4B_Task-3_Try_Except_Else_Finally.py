try:
    number = int(input("Enter a number: "))

except ValueError:
    print("Invalid input")

else:
    print("Square:", number * number)

finally:
    print("Program finished")