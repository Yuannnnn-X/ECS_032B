# Yuan Xie hw07

"""
1. Top k Frequent Elements
"""
import heapq # According to instruction, feel free to use Python’s heapq library
# https://docs.python.org/3/library
def kFrequent(nums, k): # k most frequent elements in the Python list using heap
    newnums = [] # build a new list to contain the "unique" elements in the list nums
    for element in nums: # traverse all the elements in nums
        if element not in newnums: # if it is not in the new list newnums
            newnums.append(element) # append the new element
        else: # for the repeated ones just continue and ignore it
            continue
    if k <= 0 or nums == []: # this is a special case, which means that k is smaller than or equal to 0
        return [] # an empty list should be returned in this case
    if k > len(newnums): # if the index is beyond the highest value
        return kFrequent(nums, len(newnums)) # change k into the length of the newnums
    else: # for the other normal cases
        AppearanceTimes = {} # Count the times of appearance of each element
        for i in nums: # traverse all the numbers in the list
                if i not in AppearanceTimes: # i is not in the dictionary, which means i is a new "type" of item
                    AppearanceTimes[i] = 1 # initialize the value of the key as 1
                else: # the else case means the key has already been in the dictionary
                    AppearanceTimes[i] = AppearanceTimes[i] + 1 # add 1 to the previous value of the key
        MinHeap = [] # construct a min heap
        for num, count in AppearanceTimes.items(): # traverse the mapping pair in AppearanceTimes
                                                   # the method .items() gives a list of (key,value) tuples (11/29 note last quarter)
            """
            This is the explanation according to the website provided
            heapq.heappush(heap, item)
            Push the value item onto the heap, maintaining the heap invariant.
            """
            heapq.heappush(MinHeap, (-count, num)) # Push the tuple (-count, num) onto the heap
            # it is important to use "-count" here because heapq is used for minimum heap, count can be change from biggest to smallest with minus sign    
        result = [] # initialize the result as an empty list
        for i in range(0,k): # traverse
            """
            This is the explanation according to the website provided
            heapq.heappop(heap)
            Pop and return the smallest item from the heap, maintaining the heap invariant.
            If the heap is empty, IndexError is raised.
            To access the smallest item without popping it, use heap[0].
            """
            result.append(heapq.heappop(MinHeap)[1]) # append the first k elements from the heap
        return result # ultimately return the result......


"""
# I also tried to use a method without heapq, but it can only work in part of these test cases.
def kFrequent1(nums, k): # k most frequent elements in the Python list using heap
    if k <= 0: # this is a special case, which means that k is smaller than or equal to 0
        return [] # an empty list should be returned in this case
    else: # for the other normal cases
        # Define a dictionary to store the frequency of each element
        AppearanceTimes = {} # construct the dictionary and it should be currently empty
        for i in nums: # traverse all the numbers in the list
            if i not in AppearanceTimes: # i is not in the dictionary, which means i is a new "type" of item
                AppearanceTimes[i] = 1 # initialize the value of the key as 1
            else: # the else case means the key has already been in the dictionary
                AppearanceTimes[i] = AppearanceTimes[i] + 1 # add 1 to the previous value of the key
        MinHeap = [] # Create a min heap
        for key in AppearanceTimes: # traverse all the keys in the dictionry AppearanceTimes
            times = AppearanceTimes[key] # use "times" to represent the value of the key in the dictionary
            if len(MinHeap) < k: # when the length of the heap is smaller than k, it is normal to find satisfied items
                MinHeap.append([times,key]) # append the mapping pair into the minimum heap
                IndexofLast = len(MinHeap) - 1 # the index of the last mapping pair in MinHeap
                while IndexofLast > 0: # make a while loop and the condition is that the IndexofLast should be greater than 0
                    if MinHeap[(IndexofLast - 1) // 2][0] > MinHeap[IndexofLast][0]: # when the parent is greater than the last node
                        # swap the two nodes, actually the two items in the list
                        MinHeap[(IndexofLast - 1) // 2], MinHeap[IndexofLast] = MinHeap[IndexofLast], MinHeap[(IndexofLast - 1) // 2]
                        IndexofLast = (IndexofLast - 1) // 2 # move to the parent node in the heap tree
                    else:
                        break
            else: # the frequency of the current item is greater than the value of the root
                if times < MinHeap[0][0]: # if the times of appearance of the current item is 
                    MinHeap[0] = [times,key] # then change the root with times because temporary times is smaller
                    IndexofLast = 0 # initialize the index of the last item as 0
                    while True: # while loop
                        left_child = 2 * IndexofLast + 1 # update the index of the left child in the MinHeap
                        right_child = 2 * IndexofLast + 2 # update the index of the right child in the MinHeap
                        smallest = IndexofLast # temporarily consider the smallest as the root
                        if left_child < k and MinHeap[left_child][0] < MinHeap[smallest][0]: # if left child < root
                            smallest = left_child # assign left_child as the smallest
                        if right_child < k and MinHeap[right_child][0] < MinHeap[smallest][0]: # if right child < root
                            smallest = right_child # assign right_child as the smallest
                        if smallest != IndexofLast: # if the smallest index is not the last index
                            # swap them, similar to the operation referred to before
                            MinHeap[IndexofLast], MinHeap[smallest] = MinHeap[smallest], MinHeap[IndexofLast]
                            IndexofLast = smallest # update the IndexofLast as the smallest
                        else: # for the other cases, the traverse is already finished
                            break
        result = [] # initialize the result as an empty list
        for mapping in MinHeap: # traverse the MinHeap
            result.append(mapping[1]) # append the first item of mapping
        return result # ultimately return the result......
"""


"""
2. All paths from one vertex to another in DAG
"""
def allPaths(edges, source, destination): # find all possible paths from source to destination
    paths = [] # make an empty list which will be return at the end of the function, since the return type is a python list
    PathList = [[source,[source]]] # make another list. source is the parameter. [source] is the temporary path has gone.
    while PathList != []: # traverse when the PathList is not an empty list
        group = PathList.pop() # group is the "sublist" popped from PathList. It is an auxiliary variable here
                               # PathList is temporarily empty
        vertex = group[0] # vertex is the first item of the "sublist" group
        PathSoFar = group[1] # The path gone so far is the second item of the "sublist" group
        if vertex == destination: # if the vertex is equal to the destination
            paths.append(PathSoFar) # append PathSoFar into the list paths
            continue
        for edge in edges: # traverse the edges
            if edge[0] == vertex: # if the source vertex equals the vertex above
                PathList.append([edge[1],PathSoFar + [edge[1]]]) # add the next "sublist" into PathList and this make a loop
    return paths # return the latest paths



