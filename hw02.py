class Stack:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.items:
            return self.items.pop()
        else:
            print("pop() error: Stack is empty.")
            return None

    def peek(self):
        if self.items:
            return self.items[-1]
        else:
            print("peek() error: Stack is empty.")
            return None

    def size(self):
        return len(self.items)


"""
1. postfixEval
Input type: a list of strings
Output type: a floating point number
"""
def postfixEval(expr):
    """Write your code here"""
    stack = Stack() # make the stack
    for everything in expr: # make the for loop for every element
        if everything in '+-*/': # when there's +-*/
            if stack.size() < 2:
                return None
        
            operand2 = stack.pop() # pop the second operand
            operand1 = stack.pop() # pop the first operand
            result = None
            if everything == "+": # when the sign is "+"
                result = operand1 + operand2
            elif everything == "-": # when the sign is "-"
                result = operand1 - operand2
            elif everything == "*": # when the sign is "*"
                result = operand1 * operand2
            elif everything == "/": # when the sign is "/"
                result = operand1 / operand2
            stack.push(result)

        else: # when there is only numbers
            stack.push(float(everything))
    if stack.size() == 1:
        return stack.pop()
    else:
        return None
    

"""
2. validParentheses
Input type: a string
Output type: a Boolean
"""
def validParentheses(s):
    """Write your code here"""
    stack = Stack() # build the stack
    ParDictionary = {"(":")","[":"]","{":"}"} # make the dictionary of the parentheses
    for sign in s: # Build the for loop
        if sign in ParDictionary:
            stack.push(sign) # push the sign into the stack
        elif sign in ParDictionary.values():
            if stack.isEmpty(): # when the stack is empty
                return False
            LastElement = stack.pop() # pop the last element
            if sign != ParDictionary.get(LastElement):
                return False

    return stack.isEmpty()
            


"""
3. reverseString
Input type: a string
Output type: a string
"""
def reverseString(s):
    """Write your code here"""
    stack = Stack() # build the stack
    for char in s: # build the for loop
        stack.push(char) # each char is pushed on the top of the stack
    reversed_str = "" # the new string is initially empty
    while not stack.isEmpty():
        reversed_str = reversed_str + stack.pop() # add each of these string
    return reversed_str
        
        







