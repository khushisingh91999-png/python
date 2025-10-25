# Name: Khushi Singh
# Date: 25/10/2025
# Project Title: Daily Calorie Tracker

print("Welcome to the Daily Calorie Tracker!")
print("This program helps you record your meals and calories.\n")

meal_count = int(input("How many meals did you eat today? "))

meals = []
calories = []

for i in range(meal_count):
    meal = input("Enter meal name: ")
    cal = float(input("Enter calories for " + meal + ": "))
    meals.append(meal)
    calories.append(cal)

total = sum(calories)
average = total / meal_count
calorie_limit = 2000
#limit = float(input("\nEnter your daily calorie limit: "))

print("\n----------------------------")
print("      Calorie Summary       ")
print("----------------------------")
for i in range(meal_count):
    print(meals[i], "\t", calories[i])

print("----------------------------")
print("Total:\t", total)
print("Average:\t", round(average, 2))

if total > calorie_limit:
    print("\n⚠ You exceeded your daily calorie limit.")
elif total < calorie_limit:
    print("✅ You are below your daily calorie limit.")
else:
    print("✔️ You met your daily calorie limit exactly.")
