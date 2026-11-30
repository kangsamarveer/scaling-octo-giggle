temperature = int(input("enter todays temperature in celcius: "))


if temperature < 20:
    print("it is cold today.")
    outfit = "jacket"
    print("wear a" , outfit)
else:
    outfit = "t-shirt"
    print("it is a warm day today")
    print("wear a", outfit)

is_raining = input("is it raining?  (yes/no): ")
if is_raining == "yes":
    print("bring an umbrella")

wind_speed = int(input("enter the wind speed in km/h: "))               

if wind_speed > 30:
    needa_windbreaker = "yes"
    print("it is windy today. ")
    print("wear a windbreaker over your", outfit)
else:
    needs_windbreaker = "no"
    print("it is calm today,")
    print("no windbreaker needed over you", outfit)
has_puddles = input("are these puddles on the ground? (yes/no): ")
if has_puddles == "yes":

    shoes = "boots"

    print("The ground is wet.")

    print("Wear", shoes)

else:

    shoes = "sneakers"

    print("The ground is dry.")

print("Wear", shoes)

# PART 9: This message always prints, no matter what was chosen above

print("")

print("Weather check complete!")

# PART 10: Print the final outfit summary

print("===== WEATHER OUTFIT PICKER =====")

print("Temperature:", temperature)

print("Outfit Chosen:", outfit)

print("Raining:", is_raining)

print("Windbreaker Needed:", needs_windbreaker)

print("Shoes Chosen:", shoes)

print("===================================")