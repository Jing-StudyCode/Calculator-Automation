def SelectionSort(a):
    n = len(a)
    for i in range(n-1):
        min = i
        for j in range(i+1,n):
            if a[min] > a[j]:
                min = j
        a[i],a[min] = a[min],a[i]
        print(a)
a = [8,5,6,4,3,7,10,2]
SelectionSort(a)
