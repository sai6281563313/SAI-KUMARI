def selectionsort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i +i,n):
            if arr[j] + arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index]
    
    return arr 
nums = (5,4,3,1,2)
print (selectionsort(nums))