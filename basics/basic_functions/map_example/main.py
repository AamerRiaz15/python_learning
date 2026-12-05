celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(num):
    return num * 9/5 + 32

converted_temps = list(map(to_fahrenheit, celsius))
converted_temps_lambda = list(map(lambda x: x * 9/5 + 32, celsius))

print(converted_temps)
print(converted_temps_lambda)

# F = C × 9/5 + 32
