from collections import *

"""
1. Tests whether the letters in a string can be permuted to form a palindrome.
"""
def canFormPalindrome(s):
    CharCounts = {} # Create a dictionary to store character counts
    # Count the times of appearance of each character in the string
    for item in s: # traverse al the items in string s
        if item not in CharCounts: # when the item is not the dictionary temporarily
            CharCounts[item] = 1 # initialize the value of the key in the dictionary from 1
        else: # when the item has already been in the dictionary with a value
            CharCounts[item] = CharCounts[item] + 1 # just add one to the value  
    # Count how many characters have an odd count
    OddCount = 0 # initialize the number of odd numbers from 0
    for number in CharCounts.values(): # traverse all the values in the dictionary
        if number % 2 != 0: # differentiate whether the number of appearance of the item is odd
            OddCount = OddCount + 1 # if it is odd, add one to OddCount 
    # For a string to form a palindrome, it can have at most one character with an odd count
    return OddCount <= 1 # Boolean expression which return True or False


"""I come up with another method but I am not sure whether it is hashing
def canFormPalindrome1(s):
    hashlist = [0] * 128 # there are 128 ASCII characters, make a list of length of 128
    if s == "": # when s is an empty string
        return True # return True
    for i in s: # for every item in s
        position = ord(i) % 128 # the position of the item should be the remainder
        hashlist[position] = hashlist[position] + 1 # add one at the position
    TimeAppearance = 0 # initialize the time appearance
    for count in hashlist:
        if count % 2 != 0: # count the number of appearance of every odd item
            TimeAppearance = TimeAppearance + 1
    return TimeAppearance <= 1 # check whether there are more than one item take place by odd times.
"""


"""
2. Determines if it is possible to write an anonymous letter using a book.
"""
def anonymousLetter(book, letter):
    if letter == "": # when there is nothing in letter
        return True # it should always be True
    # Create two dictionaries
    BookCharacter = {} # store character counts from book
    LetterCharacter = {} # store character counts from letter
    for character in book: # traverse all the character in book，character is the key
        if character not in BookCharacter: # when the character is not in the dictionary of BookCharacter
            BookCharacter[character] = 1 # initialize the value of the key
        else: # when the character has already been in the dictionary
            BookCharacter[character] = BookCharacter[character] + 1 # just add one to the value
    for Character in letter: # traverse all the character in letter，Character is the key
        if Character not in LetterCharacter: # when the Character is not in the dictionary of LetterCharacter
            LetterCharacter[Character] = 1 # initialize the value of the key
        else: # when the Character has already been in the dictionary
            LetterCharacter[Character] = LetterCharacter[Character] + 1 # just add one to the value
    for i in LetterCharacter: # traverse all the items in LetterCharacter
        # when the item does not exist in BookCharacter or BookCharacter has fewer the item
        if i not in BookCharacter or BookCharacter[i] < LetterCharacter[i]:
            return False
    return True

    
