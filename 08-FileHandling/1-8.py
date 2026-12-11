def reads(name):
    with open(name) as file:
        content=file.read()
    return content

file_content=reads('pets.txt')
file_line = file_content.splitlines()
file_words = file_content.split()

print(file_content)
print(len(file_words))