def f(number):
    total=0
    for i in str(number):
        total+=int(i)

    return total

print(f(1234))