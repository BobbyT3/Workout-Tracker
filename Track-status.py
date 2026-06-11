#Ask user if they worked out 
print("Daily Workout Log (M-F)")
print("MONDAY:")
answer = input("Did you workout today? ")
if answer != "yes":
    quit()
#what exercise
if answer == "yes":
    exercise = input("Great! What exercise did you perform today? ")
#time commited into exercise
time = input(("How long was the ") + (exercise) + ("? "))

print()

#print summary (print(exercise))
print("MONDAY: ")
print(("Did you workout today?: ") + (answer))
print(("What exercise did you perform today?: ") + (exercise))
print(("How long was the ") + (exercise) + (": ") + (time))