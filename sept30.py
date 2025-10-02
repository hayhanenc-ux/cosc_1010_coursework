# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:11:56 2025

@author: hayhanenc
"""

def naming(fname,lname):
    my_str = f'{fname.title()} {lname.title()}'
    return my_str

print('Hello user! At any point, type q to quit')
while True:
    first = input('User, enter your first name: \n')
    if(first.lower() == 'q'):
        break
    
    last = input('User, enter your last name: \n')
    if(last.lower() == 'q'):
        break
    
    formatted_name = naming(first,last)
    
    print(f'Greetings, {formatted_name}!')
    
