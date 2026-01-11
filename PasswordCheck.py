while True: #loops until valid password is entered
  password = input("Enter a password with at least 8 characters, an uppercase and lowercase character, a number, and a symbol (_, -, *, ?): ") #takes user input

  if len(password) < 8: #checks if password is long enough, skips rest of current loop if too short
    print("Invalid password, please enter another password: ")
    continue
    
  #variables used to track password validity
  upCheck = False
  lowCheck = False
  symCheck = False
  numCheck = False

  for i in password: #checks to see if it's uppercase, lowercase, a symbol, or a number
    if i.isupper():
      upCheck = True
    if i.islower():
      lowCheck = True
    if i.isdigit():
      numCheck = True
    if i in "_-*?":
      symCheck = True

  if lowCheck and upCheck and symCheck and numCheck: #if all conditions are met, loop is stopped using break
    break
  else:
    print("Invalid password, please enter another password: ")

print("Valid password")
