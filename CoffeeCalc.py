weeks = int(input("How many weeks are in this month? "))  # user input
cups_per_week = 5  # 1 cup each on Mon, Tue, Wed, Thu, Fri
total_cups = weeks * cups_per_week  # arithmetic operation
average_per_day = total_cups / (weeks * 7)  # calculate daily average
print("You drink", cups_per_week, "cups of coffee per week.")
print("That’s", total_cups, "cups of coffee in", weeks, "weeks.")
print("On average, you drink about", round(average_per_day, 2), "cups per day.")
print("Keep sipping responsibly! ☕")
