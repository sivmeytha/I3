def celsius_to_fahrenheit(c, round_to = 1):
    far = (c * 9 / 5) + 32
    return round((c * 9 / 5) + 32, round_to)

def fahrenheit_to_celsius(f, round_to=1):
    cel = (f - 32) * 5 / 9
    return round((f - 32) * 5 / 9, round_to)

print("\n(a) Use for loop with range(0, 101, 20) to print the conversion table below.")
print("\n  °C  |   °F")
print("-----+-------")
for c in range(0, 101, 20):
    print(f"{c:5} | {celsius_to_fahrenheit(c):6}")

print("\n(b) Convert 98.6 °F (normal body temperature) to Celsius.")
print("-->", "98.6 °F =", fahrenheit_to_celsius(98.6), "°C")

print("\n(c) Convert 37 °C to Fahrenheit and back again. Do you get 37.0?")
print("-->", "Round trip 37 °C: ", fahrenheit_to_celsius(celsius_to_fahrenheit(37)), "\n")

print("\n(d) Call one function with round_to=3. Why is a default argument useful here?")
print("-->", fahrenheit_to_celsius(212, round_to = 3), "\n")