# Light years to miles converter 

distance = float(input("Enter the distance: "))
unit = input("Enter the unit (AU/M): ")



if unit == "AU":
    distance = distance * 5.879**12
    print(f"The distance in mi is {distance} mi.")
elif unit == "M":
    distance = distance / 5.879**12
    print(f"The distance in Au is {distance} Au.")
else:
    print("Please enter a valid unit.")
