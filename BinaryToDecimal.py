binary = input("Enter your Binary: ")

decimal = 0
length = len(binary)

for i in range(length):
    digit = int(binary[i])
    decimal = decimal + digit * (2 ** (length - i - 1))

print("Decimal : ", decimal)
