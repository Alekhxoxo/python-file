print("Alekh Singh Panwar")
print("0863CS241023")

faculty = {
    'name': ['avijeet vyas', 'ashu vyas'],
    'dept': ['CSE', 'MBA'],
    'age': [34, 33],
    'salary': [48000, 50000]
}

print(faculty)
print(len(faculty))

print(faculty['dept'])
faculty['dept'] = 'ECE'

for a in faculty.keys():
    print(a)

for a in faculty.values():
    print(a)

for a, b in faculty.items():
    print(f'{a} is {b}')
