job='Software Engineer'
originfilename='it_company.csv'
destination='software_engineer.txt'

with open(originfilename, 'r') as file:
    with open(destination, 'w') as file1:
        for line in file:
            if job in line:
                file1.write(line)
