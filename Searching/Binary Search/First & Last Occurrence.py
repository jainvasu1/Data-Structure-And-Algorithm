#Problem : Find first and last position of target in sorted array.
#Example: [1,2,2,2,3]

#Target:2

#Answer:
#First = 1
#Last = 3
#Key Logic
#1.First Occurrence : Store answer, Move left
#2.Last Occurrence : Store answer, Move right
#Complexity: O(logn)

#CODE :

def first_occurrence(arr, target):
    
    low = 0
    high = len(arr) - 1
    ans = -1

    while low <= high:

        mid = (low + high) // 2

        if arr[mid] == target:
            ans = mid
            high = mid - 1      # move left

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
            low = mid + 1       # move right

        elif arr[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return ans


arr = [1,2,2,2,3]
target = 2

first = first_occurrence(arr, target)
last = last_occurrence(arr, target)

print("First =", first)
print("Last =", last)

# Output :
# First = 1
# last = 3