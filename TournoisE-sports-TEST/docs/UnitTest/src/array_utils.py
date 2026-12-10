# src/array_utils.py
def find_minimum(arr):
    if not arr:
        raise ValueError("Array must not be empty")
    
    minimum_value = arr[0]
    for num in arr:
        if num < minimum_value:
            minimum_value = num
    return minimum_value
