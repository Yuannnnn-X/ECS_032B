"""
Queue class used for Problem 1
"""
class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        self.items.insert(0, item)

    def dequeue(self):
        return self.items.pop()

    def size(self):
        return len(self.items)

"""
Node class used for Problem 2-5
"""
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def getData(self):
        return self.data

    def getNext(self):
        return self.next

    def setData(self, data):
        self.data = data

    def setNext(self, node):
        self.next = node



"""
1. Stack2 class
Implement stack data structure using queue
"""
class Stack2:
    def __init__(self):
        # Write your definition for __init__ here
        self.queue = Queue() # initiate stack2 by using a queue

    def isEmpty(self):
        # Write your definition for isEmpty here
        return self.queue.isEmpty() # the stack is empty means the queue is also empty

    def push(self, item):
        # Write your definition for push here
        self.queue.enqueue(item) # push the item into the stack is equivalent to enqueue the item

    def pop(self): # the popped item is the last item of the queue
        # Write your definition for pop here
        for i in range(self.queue.size() - 1): # make a for loop
            dequeued_item = self.queue.dequeue() # dequeue the items of the queue
            self.queue.enqueue(dequeued_item) # move the items to the last item of the queue
        popped_item = self.queue.dequeue() # pop the first item of the queue
        return popped_item # return the popped item

    def peek(self): # the peeked item is the last item of the queue
        # Write your definition for peek here
        for j in range(self.queue.size()-1): # make a for loop
            peeked = self.queue.dequeue() # dequeue the items of the queue
            self.queue.enqueue(peeked) # move the items to the last item of the queue
        peeked_item = self.queue.dequeue() # dequeue the last item of the queue
        self.queue.enqueue(peeked_item) # enqueue the last item into the queue again
        return peeked_item
        

    def size(self):
        # Write your definition for size here
        return self.queue.size() # the size of the stack is same as the size of the queue


"""
2. transform(lst)
Transform an unordered list into a Python list
Input: an (possibly empty) unordered list
Output: a Python list
"""
def transform(lst):
    # Write your code here
    python_list = [] # build a python list
    current_item = lst
    while current_item: # while in the current_item
        python_list.append(current_item.getData()) # append each of the items to the python list
        current_item = current_item.getNext() # move to the next item in the linked list
    return python_list



"""
3. concatenate(lst1, lst2)
Concatenate two unordered lists
Input: two (possibly empty) unordered list
Output: an unordered list
"""
def concatenate(lst1, lst2):
    # Write your code here
    if lst1 is None: # when the first linked list is None
        return lst2 # it is just the second linked list
    if lst2 is None: # when the second linked list None
        return lst1 # it is just the first linked list
    else:
        lst1.next = concatenate(lst1.next, lst2) # make a recursion to combine the two linked lists
    return lst1



"""
4. removeNodesFromBeginning(lst, n)
Remove the first n nodes from an unordered list
Input:
    lst -- an (possibly empty) unordered list
    n -- a non-negative integer
Output: an unordred list
"""
def removeNodesFromBeginning(lst, n):
    # Write your code here
    if n == 0: # when nothing is needed
        return lst # the linked link is still the linked list
    current = lst
    for i in range(n-1):
        if current is None: # make sure not to move beyond the end of the linked list
            return None # there should be nothing
        current = current.next # to the next node
    if current is None: # when the linked list itself is shorter than n
        return None # there should be nothing
    lst = current.next # update the head of the linked list
    return lst



"""
5. removeNodes(lst, i, n)
Starting from the ith node, remove the next n nodes
(not including the ith node itself).
Assume i + n <= lst.length(), i >= 0, n >= 0.
Input:
    lst -- an unrdered list
    i -- a non-negative integer
    n -- a non-negative integer
Output: an unordred list

lst = [1, 2, 3, 4, 5]
i = 2
n = 2
return [1, 2, 5]

i = 1
n = 2
return [1, 4, 5]

i = 0
n = 2
return [3, 4, 5]
"""
def removeNodes(lst, i, n):
    # Write your code here
    if lst == None: # when there is nothing in the linked list
        return None # the result should be "None"
    elif n == 0: # when n = 0, it means nothing is needed to be stripped
        return lst # return the list without anything changed
    else:
        if i == 0: # when the items will be removed starting from the first node
            return lst.next # just remove it and show the next item
        temporary = lst
        for something in range(i-1): # for everything before the i th item
            temporary = temporary.next # keep it in the linked list and move to the next item
        nextone = temporary.next # nextone means the item needed to be removed
        for otherthing in range(n):
            if nextone == None: # when there is no "nextone"
                break # just break it and remain the part which is not changed
            nextone = nextone.next # move to the next "nextone"
        temporary.next = nextone
        return lst








