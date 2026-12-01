month = int(input("Enter month number (1..12): "))
day = int(input("Enter the day number of the month: "))

if month < 1 or month > 12:
    max_days = 0
elif month == 2:
    max_days = 28
elif month in (4, 6, 9, 11):
    max_days = 30
else:
    max_days = 31

day_ok = 1 <= day <= max_days

message = f"Day {day} for the month {month}"
if day_ok:
    print(f"{message} is correct") 
else:
    print(f"{message} is incorrect")


