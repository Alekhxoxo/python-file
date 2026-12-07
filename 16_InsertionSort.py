print("Alekh Singh Panwar")
print("0863CS241023")

def insertion_sort(arr):
    for i in range(1, len(arr)):
        pos = i - 1
        temp = arr[i]

        while temp <= arr[pos] and pos >= 0:
            arr[pos + 1] = arr[pos]
            pos = pos - 1

        arr[pos + 1] = temp

arr = eval(input('enter the elements :'))
print(f'unsorted array {arr}')
insertion_sort(arr)
print(f'sorted array {arr}')
