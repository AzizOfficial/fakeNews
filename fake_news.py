
"""
    File: fake_news.py
    Author: Abdulaziz Mubarak
    Course: CSC 120, Fall 2024
    Purpose: This program processes file's titles and 
    outputs the most commonly used words.
"""

import string 
import csv

class Node:
    """
    Represents a node in a linked list which has three attributes 
    a word, its count, and a reference to the next node. Also, has the 
    same function as insert()
    """
    def __init__(self, word):
        """
        Initializes a Node with a word, 
        sets count to 1,
        next is equal to None

           Parameters: 
                word: (str) word represented by the node.

           Returns: 
                None
        """
        self._word = word
        self._count = 1
        self._next = None

    def word(self):
        """
        Returns ._word

           Parameters: 
                None

           Returns: 
                (str) the word stored in this node.
        """
        return self._word

    def count(self):
        """
        Returns the count of word

           Parameters: 
                None

           Returns: 
                (int) the count of word 
        """
        return self._count

    def next(self):
        """
        Returns the next node

           Parameters: 
                None

           Returns: 
                the next node in the LinkedList
        """
        return self._next

    def set_next(self, target):
        """
        Updates the pointer to next node

           Parameters: 
                target: the node that replaces next node

           Returns: 
                None
        """
        self._next = target

    def incr(self):
        """
        Adds 1 to count

           Parameters: 
                None

           Returns: 
                None
        """
        self._count += 1

    def __str__(self):
        """
        Returns a string representation of the node

           Parameters: 
                None

           Returns: 
                word and count in a format
        """
        return "{} : {}".format(self._word, self._count)

class LinkedList:
    """
    Represents a linked list of words and their count
    """
    def __init__(self):
        """
        Initializes an empty linked list

           Parameters: 
                None

           Returns: 
                None
        """
        self._head = None

    def is_empty(self):
        """
        Checks if the linked list is empty.

           Parameters: 
                None

           Returns: 
                True if the list is empty 
                False if the list is not empty
        """
        if self._head == None:
            return True
        else:
            return False

    def head(self):
        """
        Returns self._head. The head node of ll

           Parameters: 
                None

           Returns: 
                the head node
        """
        return self._head

    def update_count(self, word):
        """
        Updates the count of the word in ll. Adds a
        new node if the word is not found

           Parameters: 
                word: (str) the word to be updated or added.

           Returns: 
                None
        """
        cur = self._head 
        prev = None
        # Goes through the linkedlist to find the word
        while cur:
            if cur.word() == word:
                return cur.incr()
            prev = cur
            cur = cur.next()
        # Adds a new node if the word is not found
        new = Node(word)
        if prev == None:
            self._head = new
        else:
            prev.set_next(new)
    
    def rm_from_hd(self):
        """
        Removes the head node and returns it

           Parameters: 
                None

           Returns: 
                the head of linked list
        """
        # if head is not empty
        if self.is_empty() != True:
            node_rm = self._head
            self._head = self._head.next()
            node_rm.set_next(None)
            return node_rm
        else:
            return None
    
    def insert_after(self, node1, node2):
        """
        Inserts node2 after node1 in the linked list.

           Parameters: 
                node1: the node before node2.
                node2: the node to be inserted.

           Returns: 
                None
        """
        # if node1 exists
        if node1 != None:
            # insert using set_next
            node2.set_next(node1.next())
            node1.set_next(node2)

    def sort(self):
        """
        Sorts the linked list in descinding order

           Parameters: 
                None

           Returns: 
                None
        """
        # source: long problem for sorting a linked lists
        # if head is empty or if ll is 1 value
        if self._head == None or self._head.next() == None:
            return

        final_lst = None
        # if ll is not empty 
        while self._head:
            # goes through the list and sorts it
            cur = self._head
            self._head = self._head.next()

            if final_lst is None or cur.count() > final_lst.count():
                cur.set_next(final_lst)
                final_lst = cur
            else:
                prev = final_lst
                while prev.next() != None and \
                prev.next().count() >= cur.count():
                    prev = prev.next()
                cur.set_next(prev.next())
                prev.set_next(cur)
        self._head = final_lst
    
    def get_nth_highest_count(self, n):
        """
        Returns the count of word at a specified position in the LinkedList

           Parameters: 
                n: (int) the position to return count of.

           Returns: 
                (int) the count at position n
        """
        cur = self._head
        i = 0
        # Go through list until it reaches nth position
        while cur:
            if i == n:
                return cur.count()
            else:
                i += 1
                cur = cur.next()
        # return None if empty
        return None

    def print_upto_count(self, n):
        """
        Prints all words in linked list that have a count greater
        than or equal to n

           Parameters: 
                n: (int) the minimum limit

           Returns: 
                None
        """
        cur = self._head
        # Go through list and print each node equal to or 
        # greater than n
        while cur:
            if cur.count() >= n:
                print(f"{cur.word()}: {cur.count()}")
            cur = cur.next()

    def __str__(self):
        """
        Returns a string representation of linked list

           Parameters: 
                None

           Returns: 
                (str) the list of words and their counts in the linked list.
        """
        final = []
        cur = self._head
        while cur:
            final.append(f"{cur.word()} : {cur.count()}")
            cur = cur.next()
        return "\n".join(final)

def processing_title(title):
    """
    Processes a title by removing punctuation and splitting it into words.
    

       Parameters: 
            title: (str) the title to process.

       Returns: 
            (list) a list of updated words.
    """
    updated_title = ""
    # Replaces punctuations with spaces 
    for c in title:
        if c not in string.punctuation:
            updated_title += c
        else:
            updated_title += " "
    # Splits the title into words
    words = updated_title.split()

    updated_words = []
    # check if words have a greater length than 2
    for w in words:
        if len(w) > 2:
            updated_words.append(w.lower())
    return updated_words

def main():
    """
    Main function reads file, processes the title, and 
    outputs the most frequently used words
    
       Parameters: 
            None

       Returns: 
            None
    """
    # Reads input file
    fname = input()
    file = open(fname)
    # Creates an instance of ll
    words_ll = LinkedList()
    # Reads the CSV file
    csvreader = csv.reader(file)
    # Processes all the titles
    for itemlist in csvreader:
        title = itemlist[4]
        words = processing_title(title)
        for w in words:
            # update each count of word
            words_ll.update_count(w)

    file.close()
    # Sort the linked list
    words_ll.sort()
    # print n top words
    n = int(input())
    highest_c = words_ll.get_nth_highest_count(n)
    # Prints all words with counts that are greater
    # than or equal to nth highest count
    if highest_c:
        words_ll.print_upto_count(highest_c)

main()