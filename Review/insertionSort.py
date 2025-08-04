"""
CLRS Chapter 2 INSERTION-SORT(A) Code Example
Changed Psuedocode to fit Python

"""
def insertionSort(a: list):
    for j in range(1, len(a)):
        key = a[j]
        i = j - 1
        while i > -1 and a[i] > key:
            a[i + 1] = a[i]
            i = i - 1
        a[i + 1] = key

""""
CLRS Exercise 2.1-2
"""
def insertionSortDesc(a: list):
    for j in range(1, len(a)):
        key = a[j]
        i = j - 1
        while i > -1 and a[i] < key:
            a[i + 1] = a[i]
            i = i - 1
        a[i + 1] = key

a = [5, 2, 4, 6, 1, 3]

print(a)
insertionSort(a)
print(a)

print(a)
insertionSortDesc(a)
print(a)

