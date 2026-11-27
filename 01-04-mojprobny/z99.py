def f(text):
    result = ''
    for i in text.split():
        result+=i[0]
    return result
print(f('Krakow University of Economics'))