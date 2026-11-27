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


#version02
event = str(input("What is the Event? -> "))
meal_cost = float(input("What was the meal cost? -> "))
service_charge = float(input("What was the service charge? -> "))
group_size = int(input("What is the group size? -> "))
grand_total = meal_cost+service_charge
total_per_person = grand_total/group_size


print("Welcome to PayUp!")
print()
print(f"Here's the breakdown for {event}: ")
print()
print(f"Cost: ${meal_cost}")
print(f"Service charge: ${service_charge}")
print("Group Size:", group_size)
print(f"Grand Total: ${grand_total}")
print()
print("Each person must PayUp:", total_per_person)
