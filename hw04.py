# hw04 of Yuan Xie
"""
Problem 1
"""
def smallest(plist):
    if len(plist) == 1: # when the length of the python list is only 1
        return plist[0] # the smallest value should be the only value of the python list
    else: # for the cases when the length of the list is not 1
        # find the minimum value between the first value
        # and the rest of the values, it can be a recursion
        return min(plist[0],smallest(plist[1:]))

"""
Problem 2 (linear version)
"""
def linearSearchValueIndexEqual(plist):
    tmp = [] # make an empty list
    index = 0 # initiate the index which is zero
    while index < len(plist): # the while loop means in plist
        if plist[index] == index: # when the element equals to index
            tmp.append(plist[index]) # append it to the right end of tmp
        index = index + 1 # add one to the index
    return tmp

    

"""
Problem 2 (binary version)
"""
def binarySearchValueIndexEqual(plist):
    left = 0 # define the left value
    right = len(plist) - 1 # define the right value
    satisfied = [] # make an empty list containing satisfied numbers
    while left <= right:
        mid = (left + right) // 2 # mid index should be the average of left and right
        if mid == plist[mid]: # when the mid is just satisfied
            satisfied.append(mid) # append it
            leftnew = mid - 1 # the left part new bound
            rightnew = mid + 1 # the right part new bound
            while leftnew >= left and plist[leftnew] == leftnew:# when leftnew is satisfied
                satisfied.append(leftnew) # append it
                leftnew = leftnew - 1 # change the new bound
            while rightnew <= right and plist[rightnew] == rightnew: # when rightnew is satisfied
                satisfied.append(rightnew) # append it
                rightnew = rightnew + 1 # change the new bound
            break
        if plist[mid] > mid: # when the mid is greater than its index
            right = mid - 1
        if plist[mid] < mid: # when the mid is smaller than its index
            left = mid + 1
    return satisfied # return the satisfied list
                
            
                                               
    
   


"""
Problem 3 (ladder)
"""

def ladder(rungs):
    if rungs == 0: # for the case the the number of rungs is 0
        return 1 # obviously it should be one
    elif rungs == 1: # for the case the number of rungs is 1
        return 1 # there is only one possibility: 1 rung
    elif rungs == 2: # for the case the number of rungs is 2
        return 2 # there are two possibilities: 2 rungs and 1 rung + 1 rung
    else: # for the other cases
        # ladder(rungs) is derived from ladder(rungs - 1)+1 rung and ladder(rungs - 2)+2 rungs
        # hence, the recursion expression should be the sum of them
        return ladder(rungs - 1) + ladder(rungs - 2)
    



