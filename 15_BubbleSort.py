print("Alekh Singh Panwar")
print("0863CS241023")

def bubble_sort(arr):
    for i in range(len(arr) - 1):
        for j in range(i + 1, len(arr)):
            if arr[i] >= arr[j]:
                arr[i], arr[j] = arr[j], arr[i]

arr = eval(input('enter the elements :'))
print(f'unsorted array {arr}')
bubble_sort(arr)
print(f'sorted array {arr}')
