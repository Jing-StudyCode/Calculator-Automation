# def SelectionSort(a):
#     n = len(a)
#     for i in range(n-1):
#         min = i
#         for j in range(i+1,n):
#             if a[j] < a[min]:
#                 min = j
#         a[i],a[min] = a[min],a[i]
#         print(a)
# a = [8,5,6,4,3,7,2]
# SelectionSort(a)
# def SelectionSort(a):
#     n = len(a)
#     for i in range(n-1):
#         min = i
#         for j in range(i+1,n):
#             if a[j] < a[min]:
#                 min = j
#         a[i],a[min] = a[min],a[i]
#         print(a)
# a = [9,11,13,4,6,5,7,12,1,10,2,8,3,16,14]
# SelectionSort(a)

def BubbleSort(a):
    n = len(a)
    for i in range(n-1,-1,-1):
        for j in range(0,i):
            if a [j] > a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
        print(a)
a = [8,5,6,4,3,7,2]
BubbleSort(a)