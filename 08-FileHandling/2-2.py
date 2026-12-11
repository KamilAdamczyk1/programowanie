seven_wonders = [
   "Great Wall of China",
   "Petra",
   "Christ the Redeemer",
   "Machu Picchu",
   "Chichen Itza",
   "Roman Colosseum",
   "Taj Mahal"
]

file_name='seven_wonders.txt'

sortedwonders=sorted(seven_wonders)
with open(file_name, 'w') as file:
    for line in sortedwonders:
        file.write(line+'\n')