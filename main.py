base = int(input("Enter any number: "))
exponent = int(input("Enter any number (power): "))

result = 1

for _ in range(exponent):
    result *= base

print(f"{base} to the power of {exponent} is {result}")
