print('Alekh Singh Panwar')
print('0863CS241023')

print('''
----------------------------------------
      lets play game
      rock paper scissor
----------------------------------------
           rules
      rock -- paper = paper
    paper -- scissor = scissor
      rock -- scissor = rock
----------------------------------------
''')

u1 = input('enter player 1 name :')
u2 = input('enter player 2 name :')

c1 = input('player 1 choose r/p/s :')
c2 = input('player 2 choose r/p/s :')

if c1 == c2:
    print('its draw !!')
elif ((c1 == 'r' and c2 == 's') or
      (c1 == 'p' and c2 == 'r') or
      (c1 == 's' and c2 == 'p')):
    print(u1, ' won ')
elif ((c2 == 'r' and c1 == 's') or
      (c2 == 'p' and c1 == 'r') or
      (c2 == 's' and c1 == 'p')):
    print(u2, ' won ')
else:
    print('invalid choice ')
