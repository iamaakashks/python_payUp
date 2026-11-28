'''
format floats inside f-strings, numbres like: 34.499999998, needs to be handled and make it like: 34.49
'''

funds_remaining = 200.3
print(f"This month, I have ${funds_remaining:.2f} after I pay all of my bills") # -> :.2f represent two decimal point to float
print(f"This month, I have ${round(funds_remaining, 2)} after I pay all of my bills")