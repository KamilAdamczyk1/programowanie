# 5x5 cinema seating
# A = Available, B = Booked
cinema_seats = [
   ['A', 'A', 'B', 'A', 'A'],
   ['A', 'B', 'B', 'A', 'A'],
   ['A', 'A', 'A', 'A', 'B'],
   ['B', 'A', 'A', 'A', 'A'],
   ['A', 'B', 'A', 'A', 'A']
]

def seats_total(seats):
   total = 0
   for row in seats:
      for item in row:
         total+=len(item)
   return total

def seats_available(seats):
   available = 0
   for row in seats:
      for item in row:
         if item=='A':
            available+=1
   return available

def seats_booked(seats):
   return seats_total(seats) - seats_available(seats)

def seat_status(seats, row, place):
   if row<=5 and place<=5:
    if seats[row-1][place-1] == 'A': 
        return 'Available'
    else:
        return 'Unavailable'
   else:
      return 'Wrong seat' 

print('CINEMA INFORMATION TABLE')
print('Total seats:',seats_total(cinema_seats))
print('Seats available:',seats_available(cinema_seats))
print('Seats booked:', seats_booked(cinema_seats))
print('Seat in row 1, place 1:', seat_status(cinema_seats, 1, 1))
print('Seat in row 5, place 5:', seat_status(cinema_seats, 5, 5))
print('Seat in row 3, place 5:', seat_status(cinema_seats, 3, 5))
