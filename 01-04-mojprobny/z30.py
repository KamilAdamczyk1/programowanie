def f(text):
    text=text.lower()
    for i in range(len(text)):
        if text[i]==text[-1]:
            return True
        else:
            return False

print(f('kajak'))
print(f('kajaki'))
print(f('KAjak'))
