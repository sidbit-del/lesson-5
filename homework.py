#Daily planner
temperature = int(input("Enter today's temperature in Celsius: "))
 

if temperature < 20:
    activity = "Wear a jacket and go outside to play"
    print("It is cool today.")
    print("Do", activity)
else:
    activity = "go outside without a jacket"
    print("It is warm today.")
    print("Do", activity)
 
raining = input("Is it raining: ")
if raining == "yes":
 
 print("Choose an indoor activity")
 

homework_time = int(input("Enter homework time in minutes: "))
 

if homework_time > 60:
    needs_break = "yes"
    print("You have a long homework session today.")
    print("Take a short break before your hobby", activity)
else:
    needs_break = "no"
    print("Homework time is short today.")
    print("No long break needed before your hobby", activity)
 

has_free_time = input("Do you have free time today? (yes/no): ")
 

if has_free_time == "yes":
    final_task = "hobby time"
    print("You have free time today.")
    print("Enjoy your", final_task)
else:
    final_task = "planning time"
    print("You do not have much free time today.")
    print("Use some time for", final_task)
 
if raining== "yes":
    activity= "stay home and play"
    final_task="game and study and read"
else:
    final_task=final_task
    activity==activity
print("")
print("Daily activity check complete!")

 

print("===== DAILY ACTIVITY PLANNER =====")
print("Temperature:", temperature)
print("Activity Chosen:", activity)
print("Raining:", raining)
print("Study Break Needed:", needs_break)
print("Final Task:", final_task)
print("==================================")
