
# 🏁 Pit Stop Timing Optimizer 🔧
#
# 1. Ask the user for the total race time in seconds.
# 2. Ask how many pit stops were made.
# 3. Ask for the average pit stop duration (in seconds).
#
# Then:
# - Calculate the total pit stop time.
# - Calculate the percentage of the race spent in the pits.
# - Round the percentage to 2 decimal places.
#
# Finally, print all of the following:
# - Total pit stop time in seconds
# - Percentage of race time spent in pits
# - A final message if pit time > 5% of the race: "You need a new pit crew. 🛠️"

race_time= input("Entere the total race time below: ")
num_of_pit_stops= input("Enter the total number of pit stops made: ")
avarage_time_in_pit= input("Enter the avarage time per pit stop: ")
total_pit_time= int(num_of_pit_stops) * int(avarage_time_in_pit)
percentage_of_the_race_spent_in_the_pits= int(total_pit_time) / int(race_time) * 100
if percentage_of_the_race_spent_in_the_pits > 5: "You need a new pit crew. 🛠️"

print("The race was " + str(race_time) + "min long")
print("The number of pit stops was " + str(num_of_pit_stops))
print("The pit stop time was " + str(total_pit_time) + "sec")
print(f"Considering the whole race a total of {percentage_of_the_race_spent_in_the_pits:.2f}% was spent in pit stops")
if percentage_of_the_race_spent_in_the_pits > 5: print("You need a new pit crew. 🛠️")
