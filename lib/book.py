#!/usr/bin/env python3

class Book:
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count


    @property
    def page_count(self):
        #getter method for accessing the page-count property
        return self._page_count
    
    @page_count.setter
    #setter to set the page count property
    def page_count(self, count):
        if not isinstance(count, int):
            raise ValueError("Page_count must be an integer")
        
        elif count < 0:
            raise ValueError("Page count must be a positive value")
        self._page_count = count

    def turn_page(self):
        return 'Fliping the page...wow, you read fast!'
    
    def view_properties(self):
        print(f"\n You are accessing a book with the title : {self.title} and in page count : {self.page_count}")
    
title = input('Please, input the title of your book: ')
page_count = int(input("Input the page count of your book, ensure it is an integer: "))

person1 = Book(title, page_count)

print(person1)
person1.turn_page()

print(person1.view_properties())
    


    
        