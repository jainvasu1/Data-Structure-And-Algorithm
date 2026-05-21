#Problem = Array:[1,2,2,2,3,4]

#Target:2

#Output:3
#Logic
#Find first occurrence
#Find last occurrence
#Use formula:count=lastOccurrence−firstOccurrence+1

def first_occurrence(arr, target):
    
    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            ans = mid
            high = mid - 1

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return ans


def last_occurrence(arr, target):

    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            ans = mid
            low = mid + 1

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return ans


def count_occurrences(arr, target):

    first = first_occurrence(arr, target)

    if first == -1:
        return 0

    last = last_occurrence(arr, target)

    return last - first + 1


arr = [1,2,2,2,3,4]
target = 2

print(count_occurrences(arr, target))

# Output : 3