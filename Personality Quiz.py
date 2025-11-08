#grade suffixes
def get_grade_suffix(grade):
  if 10 <= grade % 100 <= 20:
      suffix = "th grade"
  else:
      suffix = {1: "st", 2: "nd", 3: "rd"}.get(grade % 10, "th")
  return suffix
  
#age suffixes
def get_age_suffix(age):
  suffix = " year old" if age == 1 else " years old"
  return suffix

#loop
while True:

#name
  user_name = input("What is your name? ")
  print("Hello " + user_name)

#loop
  while True:
      try:
#age
          user_age = int(input("How old are you? (integer) "))
          print("Ah, you are " + str(user_age) + get_age_suffix(user_age))
            
          break
      except ValueError:
          print("Invalid input. Please enter an integer (number).")

#loop
  while True:
      try:
#grade
          user_grade = int(input("What grade are you in? (integer)"))
          suffix = get_grade_suffix(user_grade)
          print("You are in " + str(user_grade) + suffix + " grade")
          break
      except ValueError:
          print("Invalid input. Please enter an integer (number).")

#hobby
  user_hobby = input("What is your hobby? ")
  print("Your hobby is " + user_hobby)

#favorite color
  user_fav_color = input("What`s your favorite color? ")
  print("Your favorite color is " + user_fav_color)

#review
  confirmation = input("So your name is " + user_name + ", you`re " + str(user_age) + get_age_suffix(user_age) + ", you`re in " + str(user_grade) + get_grade_suffix(user_grade) + " grade, your favorite color is " + user_fav_color + ", and your hobby is " + user_hobby + ". If this is correct, type 'yes', and if it's wrong, type 'no': ")

#yes or no
  if confirmation.lower() == "yes":
          print("Goodbye, have a nice day")
          break
  elif confirmation.lower() == "no":
          print("Restarting the program...")
          continue
#end of code