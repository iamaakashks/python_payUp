'''
-> input returns a string
'''
# name = input("What is your name? ")
# print("user's name is", name)

#challenge
print("="*40)
print("challenge")
print("="*40)

name = input("Enter name: ")
event = input("Enter the Event: ")
reason = input("Enter the reason: ")
excuse = f"Sorry {name}, I cannot come to the {event}, i have my personal reasoning for this: {reason}"
print(excuse)