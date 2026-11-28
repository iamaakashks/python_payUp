# #version01
# #challenge
# print("="*40)
# print("Challenge")
# print("="*40)

# event = "dinner at Fantastic Pizza"
# cost = 300
# service_charge = 30
# group_size = 3
# grand_total = cost+service_charge
# total_per_person = grand_total/group_size

# print("Welcome to PayUp!")
# print()
# print(f"Here's the breakdown for {event}: ")
# print()
# print(f"Cost: ${cost}")
# print(f"Service charge: ${service_charge}")
# print("Group Size:", group_size)
# print(f"Grand Total: ${grand_total}")
# print()
# print("Each person must PayUp:", total_per_person)


# #version02
# event = str(input("What is the Event? -> "))
# meal_cost = float(input("What was the meal cost? -> "))
# service_charge = float(input("What was the service charge? -> "))
# group_size = int(input("What is the group size? -> "))
# grand_total = meal_cost+service_charge
# total_per_person = grand_total/group_size


# print("Welcome to PayUp!")
# print()
# print(f"Here's the breakdown for {event}: ")
# print()
# print(f"Cost: ${meal_cost}")
# print(f"Service charge: ${service_charge}")
# print("Group Size:", group_size)
# print(f"Grand Total: ${grand_total}")
# print()
# print("Each person must PayUp:", total_per_person)


# #version03
# event = input("What was the event? ")
# cost = float(input("How much was the cost? ")) 
# service_charge = int(input("Was ther a tip or service charge? (Enter a whole number, eg. 20 for 20%) "))
# group_size = int(input("How many people were in your group? "))

# service_charge_total = cost*(service_charge/100)
# grand_total = cost + service_charge_total
# total_per_person = grand_total/group_size

# print("Welcom to PayUp!")
# print()
# print(f"Here's the breakdown for {event}")
# print()
# print(f"Cost: {cost}")
# print(f"Service Charge: {service_charge_total}")
# print(f"Group size: {group_size}")
# print(f"Grand total: {grand_total}")
# print()
# print(f"Each person must PayUp: ${total_per_person}")

# #version04 (format floats inside f-strings)
# event = input("What was the event? ")
# cost = float(input("How much was the cost? ")) 
# service_charge = int(input("Was ther a tip or service charge? (Enter a whole number, eg. 20 for 20%) "))
# group_size = int(input("How many people were in your group? "))

# service_charge_total = cost*(service_charge/100)
# grand_total = cost + service_charge_total
# total_per_person = grand_total/group_size

# print("Welcom to PayUp!")
# print()
# print(f"Here's the breakdown for {event}")
# print()
# print(f"Cost: {round(cost, 2)}")
# print(f"Service Charge: {service_charge_total:.2f}")
# print(f"Group size: {group_size}")
# print(f"Grand total: {grand_total:.2f}")
# print()
# print(f"Each person must PayUp: ${round(total_per_person,2)}")



#version05 (final finishing)
print("Welcom to PayUp!")

event = input("What was the event? ")
cost = float(input("How much was the cost? ")) 
service_charge = int(input("Was ther a tip or service charge? (Enter a whole number, eg. 20 for 20%) ").strip("%"))
group_size = int(input("How many people were in your group? "))

service_charge_total = cost*(service_charge/100)
grand_total = cost + service_charge_total
total_per_person = grand_total/group_size

print()
print(f"Here's the breakdown for {event}")
print()
print(f"Cost: {round(cost, 2)}")
print(f"Service Charge: {service_charge_total:.2f}")
print(f"Group size: {group_size}")
print(f"Grand total: {grand_total:.2f}")
print()
print(f"Each person must PayUp: ${round(total_per_person,2)}")