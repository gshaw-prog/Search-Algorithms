def binarySearch (searchArray, left, right, searchTerm) : 
    while left < right: 
        midPoint = left + (right - left) // 2 
        
        #check if searchTerm is present at the midPoint 
        if searchArray[midPoint] == searchTerm: 
            return midPoint
        
        #1f searchTerm is greater than midPoint, ignore the left half 
        elif searchArray[midPoint] < searchTerm: 
            left = midPoint + 1
        
        #1f searchTerm is smaller than midPoint, ignore the right half [11]
        else:
            right = midPoint -1
    # if the searchTerm is not found return -1 [11]
    return -1 

searchArray = [12,24,156,231,139] 
searchTerm = 12

result = binarySearch(searchArray, 0, len(searchArray)-1, searchTerm) 

if result != -1: 
    print("Element is present at index " + str(result)) 
else: 
    print("Element is not present in the array")