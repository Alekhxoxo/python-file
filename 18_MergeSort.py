print("Alekh Singh Panwar")
print("Roll no. - 0863CS241023")

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]
        merge_sort(left)
        print('left -->', left)
        merge_sort(right)
        print('right -->', right)

        i = j = k = 0

        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                k += 1
                i += 1
            else:
                arr[k] = right[j]
                k += 1
                j += 1

        while i < len(left):
            arr[k] = left[i]
            k += 1
            i += 1

        while j < len(right):
            arr[k] = right[j]
            k += 1
            j += 1

arr = eval(input('enter the elements :'))
print(f'unsorted list : {arr}')
merge_sort(arr)
print(f'sorted list : {arr}')
