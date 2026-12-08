# Unit converter: km to miles, Celsius to Fahrenheit, rand to dollars & kilogram to pounds


# Unit converter: kilometres to miles

km = float(input('enter the distance in kilometer: '))
miles = km * 0.621371
print(f'{km} km is {miles:.2f} miles')

#Celsius to Fahrenheit

celsius = float(input('enter the celsius: '))
fahrenheit = (celsius * 9 / 5 + 32)
print(f'{celsius} celsius is {fahrenheit:.2f} fahrenheit')

# Rands to Dollars

rands = float(input('enter the amount in rands: '))
rate = float(input('how many rands is 1 dollar today'))
dollars = (rands / rate )
print(f'{rands} rands is {dollars:.2f} dollars')
 

# kilogramns to pounds

kilo = float(input('enter the weight in kilograms: '))
pounds = (kilo * 2.20462) 
print(f'{kilo} kilo is {pounds:.2f}')