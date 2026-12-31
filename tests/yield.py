def list(*numbers):
    for number in numbers:
        yield number

for item in list(0, 10, 2031, 50):
    print(item)