###
# The car has three driving modes: Auto (A), Manual (M) and Eco (E).
# In each of these three modes, the average fuel consumption in liters
# per 100 km is 7, 9 and 6 respectively. Write a program that calculates
# total fuel consumption for a given distance in km and a given
# driving mode.
#

driving_mode = input("What's your driving mode (A/M/E)? ").strip().upper()
distance = float(input("What's the distance in km? "))

if driving_mode == "A":
    fuel_cons = 7
elif driving_mode == "M":
    fuel_cons = 9
else:
    fuel_cons = 6

total_cons = (fuel_cons/100) * distance

print(total_cons)

