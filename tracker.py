# Name:Kevin Gautam Shah
# Date; 11 november 2025
# project title:Calorie Tracker


# task 1

print("Welcome to Daily Calorie Tracker")

print("This project track your meals, calories, and keeps you healthy!")
# task2
num_meals = int(input("no. of meals:"))

meal_names = []
calorie = []

for i in range (num_meals):
    meal = input(f"Enter meal name {i+1}:")
    cal = int(input(f"enter calories for {meal}: "))

    meal_names.append(meal)
    calorie.append(cal)
# task 3
total = sum(calorie) 
average= total/num_meals
limit= int(input("enter your daily calorie limit:"))
# task 4
if average >= limit :
    print(" warning!!! you are consuming more calorie than limit ")

else :
    print("you are consuming less calorie than limit")

# task 5
print("Meal Name\t\tCalories")
print("--------------------------------")

for i in range(num_meals):
    print(f"{meal_names[i]}\t\t\t{calorie[i]}")

print(f"Total:\t\t\t{total}")
print(f"Average:\t\t{average:.2f}\n")

# Task 6 (Bonus)

save = input("\nDo you want to save this session? (yes/no): ").lower()

if save == "yes":
    from datetime import datetime
    filename = "calorie_log.txt"
    with open(filename, "w") as file:
        file.write("=========== Daily Calorie Tracker ===========\n")
        file.write(f"Session Date & Time: {datetime.now()}\n\n")
        file.write("Meal Name\tCalories\n")
        file.write("---------------------------------\n")
        for i in range(len(meal_names)):
            file.write(f"{meal_names[i]:<15}\t{calorie[i]:.2f}\n")
        file.write("---------------------------------\n")
        file.write(f"Total:\t\t{total:.2f}\n")
        file.write(f"Average:\t{average:.2f}\n")
        file.write(f"Limit:\t\t{limit:.2f}\n")
        file.write(f"Status:\t\t{'Exceeded Limit ' if average > limit else 'Within Limit '}\n")
    print(f" Session saved successfully in '{filename}'!")
else:
    print("Session not saved. Exiting program...")

print("\nThank you for using Daily Calorie Tracker!")
