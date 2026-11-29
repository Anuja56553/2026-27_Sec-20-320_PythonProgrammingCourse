class InvalidSpeedError(Exception):
    pass

try:
    speed = int(input("Enter speed: "))

    if speed < 0 or speed > 120:
        raise InvalidSpeedError("Invalid speed")

    print("Valid speed:", speed)

except InvalidSpeedError as e:
    print("Error:", e)

except ValueError:
    print("Enter a valid speed")