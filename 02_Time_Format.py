print("Alekh Singh Panwar")
print("0863CS241023")

time = input('enter the time HH:MM :')
hour = int(time[:2])
min = int(time[3:])

if hour > 24 and min > 59:
    print('invalid time !')
elif hour == 24:
    if min == 0:
        print('12:00 AM')
    else:
        print('invalid time')
elif hour == 0 and min < 60:
    print(12, ':', min, 'AM')
elif hour < 12 and min < 60:
    print(hour, ':', min, "AM")
elif hour > 12 and hour < 24:
    hour = hour - 12
    print(hour, ':', min, 'PM')
else:
    print('invalid time')
