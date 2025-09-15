def circle_area(radius):
    pi = 3.1415926535
    area = pi * radius * radius
    return area

def calculate_total(money, tax_rate_str):
    tax_rate_number = float(tax_rate_str.replace('%', ''))
    tax_decimal = tax_rate_number / 100
    tax_amount = money * tax_decimal
    total = money + tax_amount
    return total

def fahrenheit_to_celsius(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius

print("Area of a Circle")
radius = float(input("Enter the radius: "))
area_result = circle_area(radius)
print("Area:", round(area_result, 2))

print("\nTaxes")
money_amount = float(input("Enter the money amount: "))
tax_input = input("Enter tax rate: ")
total_result = calculate_total(money_amount, tax_input)
print("Total with tax:", round(total_result, 2))

print("\nTemperature")
fahrenheit_temp = float(input("Enter Fahrenheit temperature: "))
celsius_result = fahrenheit_to_celsius(fahrenheit_temp)
print("Celsius:", round(celsius_result, 4))