def read(name):
    with open(name) as file:
        content=file.read()
    return content


file_content = read('car_park.txt')
file_line = file_content.splitlines()

total=0
for i in file_line:
    total+=int(i)

print(total)

