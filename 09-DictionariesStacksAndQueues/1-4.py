person = {
   "name": "Marek",
   "surname": "Banach",
   "age": 25,
   "hobby": ["swimming","excursions"],
   "married": True,
   "phone":{"landline":"123444321","mobile":"777888999"}    
}

print(f'Name: ', [person["name"]])
print(f'Hobby: ', [person["hobby"]])
print('------------')
for key,value in person.items():
    print(f'{key} : {value}')
person['surname'] = 'Nowak'
person['married'] = False
person['gender'] = 'male'
person['hobby']+=['bicycle']
person['phone'] = {"landline":"123444321","mobile":"777888999","workphone":"313131444"}
print('------------')
for key,value in person.items():
    print(f'{key} : {value}')
