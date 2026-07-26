#grade suffixes
def get_grade_suffix(grade):
  if 10 <= grade % 100 <= 20:
      suffix = "th"
  else:
      suffix = {1: "st", 2: "nd", 3: "rd"}.get(grade % 10, "th")
  return suffix
  
#loop
while True:

#name
  name = input("What is your name?: ")
  print(f"Hello, {name}!")

#loop
  while True:
      try:
#age
          age = int(input("How old are you? (Number. Example: '15'): "))
          f_age = " year old" if age == 1 else " years old"
          break
      except ValueError:
          print("Invalid input. Please enter a number.")

#loop
  while True:
      try:
#grade
          grade = int(input("What grade are you in? (Number. Example: '4' is 4th grade): "))
          suffix = get_grade_suffix(grade)
          print(f"You are in {grade}{suffix} grade.")
          break
      except ValueError:
          print("Invalid input. Please enter a number.")

#hobby
  hobby = input("What is your favorite hobby?: ")
  print(f"Your favorite hobby is {hobby}.")

#favorite color
  fav_color = input("What is your favorite color?: ")
  print(f"Your favorite color is {fav_color}.")

#review
  print(f"So your name is {name}, you're {age}{f_age}, and you are in {grade}{suffix} grade.")
  print(f"Your favorite color is {fav_color} and your favorite hobby is {hobby}.")
  confirmation = input("If this is correct, please type 'yes'. If this is wrong, please type 'no': ")
#yes or no
  if confirmation.lower() == "yes":
          break
  elif confirmation.lower() == "no":
          print("Restarting the program...")
          continue
#end of code
