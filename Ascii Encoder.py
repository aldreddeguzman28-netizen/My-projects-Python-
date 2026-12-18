user = input("Enter any character : ")
if user.isdigit() and 0 <= int(user) <= 127:
    ascii_val = int(user)
    character = chr(ascii_val)
elif len(user) == 1:
    character = user
    ascii_val = ord(character)
else:
    print("Invalid Syntax!")
    exit()

binary_output = format(ascii_val, "08b")
print(f"CHARACTER : {character}")
print(f"ASCII Value : {ascii_val}")
print(f"BINARY : {binary_output}")