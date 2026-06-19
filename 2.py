def Bubblesort(nums):
    if nums[0]>nums[1]:
     nums[0], nums[1] = nums[1], nums[0]
    return nums
nums=[5,4,3,2,1]
print(Bubblesort(nums))

def Bubblesort(nums):
    L=len(nums)
    for i in range(L-1):
        if nums[i]>nums[i+1]:
            nums[i],nums[i+1]=nums[i+1],nums[i]
    return nums
nums=[5,4,3,2,1,2]
print(Bubblesort(nums))

def selectionsort(arr):
    n = len(arr)
    for i in range(n):
        min_index = i
        for j in range(i +i,n):
            if arr[j] + arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index]
    return arr 
    print(selectionsort([64, 25,12,22,11]))


def sum_n(n):
    if n <= 0:
      return 0 
    return n + sum_n(n-1)
print(num_n(5))


def factorial(n):
    if n==1:
       return 1
    return n*factorial(n-1)

print(factorial(5))



    
    
