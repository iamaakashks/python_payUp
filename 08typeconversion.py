cost = "300"
service_charge = "30"
print(cost+service_charge)

cost = float("300")
service_charge = 30
print(type(cost), type(service_charge))
print(cost + service_charge)

'''
both cost and service_charge are kept as strings

=> input() alway returns a string
'''

#we can see type error here
# cost = input("Enter the cost: ")
# service_charge = 30
# total_cost = cost + service_charge #will throw an data type error, because cost is a string (taken from input) and service charge is a int datatype
# print(f"Total cost: {total_cost}")

#we shoud do this way
cost = int(input("Enter the cost: "))
service_charge = 30
total_cost = cost + service_charge
print(f"Total Cost: {total_cost}")

print("\n-----------------------")
budget = "500"
print("data type of budget is:", type(budget))
budget = float(budget)
print("applying type conversion into differnt data type: ", type(budget))
budget = input("What is the budget?")
print("data type of budget (input):", type(budget))
budget = int(input("What is the budget? "))
print("data type of budget after type conversion (input):", type(budget))


#challenge
print("="*40)
print("challenge")
print("="*40)

hourly_rate = float(input("How much do you charge hourly? "))
hours_worked = input("What is your hour worked? ")

print("data type for hourly_rate is:",type(hourly_rate), "data type for hours_worked is:", type(hours_worked))
total_pay = hourly_rate*(type(hourly_rate)(hours_worked))
print("your total pay comes: ", total_pay)
