# Q1. Largest element
def largest(lst):
    big = lst[0]
    for x in lst:
        if x > big:
            big = x
    return big

# Q2. Second-largest distinct element
def second_largest(lst):
    unique = set(lst)
    if len(unique) < 2:
        return None
    unique.remove(max(unique))
    return max(unique)

# Q3. Remove duplicates
def remove_duplicates(lst):
    return list(dict.fromkeys(lst))

# Q4. Frequency of elements
def frequency(lst):
    freq = {}
    for x in lst:
        freq[x] = freq.get(x, 0) + 1
    return freq

# Q5. Common elements
def common(a, b):
    return [x for x in remove_duplicates(a) if x in b]

# Q6. Student marks and percentage (each out of 100)
def result(marks):
    total = sum(marks)
    return total, total / len(marks)

# Q7. Sort without sort()
def bubble_sort(lst):
    arr = lst.copy()
    for i in range(len(arr) - 1):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Q8. Most frequent element
def most_frequent(lst):
    freq = frequency(lst)
    return max(freq, key=freq.get)

nums = [10, 45, 23, 45, 10, 67, 10]
print("1. Largest:", largest(nums))
print("2. Second largest:", second_largest(nums))
print("3. Unique:", remove_duplicates(nums))
print("4. Frequency:", frequency(nums))
print("5. Common:", common(nums, [23, 67, 99]))
total, percent = result([80, 75, 90, 85, 70])
print("6. Total:", total, "Percentage:", percent)
print("7. Sorted:", bubble_sort(nums))
print("8. Most frequent:", most_frequent(nums))