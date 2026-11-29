numbers = list(map(int, input("Enter numbers: ").split()))

try:
    index = int(input("Enter index: "))
    print("Value:", numbers[index])

except ValueError:
    print("Enter a valid integer")

except IndexError:
    print("Index out of range")