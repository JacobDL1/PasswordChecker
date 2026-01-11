check = 1

while check == 1:
  password = input("Enter a password with at least 8 characters, an uppercase and lowercase character, and a symbol (_, -, *, ?)")

  if len(password) < 8:
    print("Invalid password, please enter another password: ")
    continue

  upCheck = False
  lowCheck = False
  symCheck = False

  for i in password:
    if i.isupper():
      upCheck = True
    if i.islower():
      lowCheck = True
    if i in "_-*?":
      symCheck = True

  if lowCheck and upCheck and symCheck:
    check += 1

print("Valid password")
