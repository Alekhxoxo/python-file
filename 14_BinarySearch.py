print("Alekh Singh Panwar")
print("0863CS241023")

def binary_search(arr, search):
    start = 0
    end = len(arr) - 1

    while start <= end:
        mid = (start + end) // 2

        if search == arr[mid]:
            return True, mid
        elif search < arr[mid]:
            end = mid - 1
        else:
            start = mid + 1

    return False, -1

arr = eval(input('enter sorted elements :'))
search = int(input('enter the search element :'))

found, pos = binary_search(arr, search)

if found:
    print(f'element found at position {pos}')
else:
    print('element not found!!')
