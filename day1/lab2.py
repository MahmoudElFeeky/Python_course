# Lab 2: task 1
print("Task 1: ")
def remove_adjacent_duplicates(nums):
  if not nums:
    return []
  
  result = [nums[0]]
  
  for i in range(1, len(nums)):
    # if diff add it 
    if nums[i] != nums[i - 1]:
      result.append(nums[i])
      
  return result
# usage
print(remove_adjacent_duplicates([1, 2, 2, 3, 3, 3, 4, 2])) 

# Lab 2: task 2
print("Task 2: ")
def combine_halves(a, b):
  a_mid = (len(a) + 1) // 2
  b_mid = (len(b) + 1) // 2
  
  a_front, a_back = a[:a_mid], a[a_mid:]
  b_front, b_back = b[:b_mid], b[b_mid:]
  
  return a_front + b_front + a_back + b_back
# usage:
print(combine_halves("abcde", "12345")) 

# Lab 2: task 3
print("Task 3: ")
def all_unique(sequence):
  return len(sequence) == len(set(sequence))
# usage:
print(all_unique([1, 5, 7, 9]))
print(all_unique([2, 4, 5, 5, 7, 9]))

# lab 2: task 4
print("Task 4: ")
def bubble_sort(arr):
  n = len(arr)
  for i in range(n):
    swapped = False
    
    for j in range(0, n - i - 1):
      if arr[j] > arr[j + 1]:
        # Swap elements
        arr[j], arr[j + 1] = arr[j + 1], arr[j]
        swapped = True

    # Break if sorted
    if not swapped:
      break
  return arr

# 
# Usage:
print(bubble_sort([64, 34, 25, 12, 22, 11, 90]))