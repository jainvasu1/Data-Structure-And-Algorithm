#Problem : Given a sorted array and a target value:

#Return index if target exists
#Otherwise return index where it should be inserted
#Example 1 : Array: [1,3,5,6]
#Target: 5
#Output: 2


#Logic : Use Binary Search. , If target not found:
#(low)

#becomes correct insert position.

def search_insert(arr, target):
    
    low = 0
    high = len(arr) - 1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            return mid

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return low


arr = [1,3,5,6]
target = 2

print(search_insert(arr, target))