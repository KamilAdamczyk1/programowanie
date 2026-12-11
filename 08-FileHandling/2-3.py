with open('healthy_lifestyle.txt', 'r') as file:
    content=file.read()


with open('copy_healthy_lifestyle.txt', 'w') as file1:
        file1.write(content)
