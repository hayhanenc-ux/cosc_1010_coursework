# -*- coding: utf-8 -*-
"""
Created on Tue Sep  9 13:55:24 2025

@author: hayhanenc

class exercises sept 9
"""

# exercise 3-4:
    
guests = ['Una Stepic', 'Vladana Ristic', 'Annika Cantrell']
    
print(f'Hello {guests[0]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[1]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[2]}, welcome home to me for tacos tonight!')


# exercise 3-5:
    
print(f'Sorry, {guests[0]} can not make it.')

guests.remove(guests[0])
guests.append('Savannah Kirkbride')
print(guests)

print(f'Hello {guests[0]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[1]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[2]}, welcome home to me for tacos tonight!')


# exercise 3-6:

print('A bigger table for the dinner was found.')

guests.insert(0,'Cylie Honstein')
guests.insert(2,'Rachael Macy')
guests.append('Olive Osmera')
print(guests)

print(f'Hello {guests[0]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[1]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[2]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[3]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[4]}, welcome home to me for tacos tonight!')
print(f'Hello {guests[5]}, welcome home to me for tacos tonight!')


# exercise 3-7:
    
print('Sorry, I can only invite 3 guests')
removed_guest = guests.pop(0)
print(f'I am sorry {removed_guest}, I have to uninvite you.')
removed_guest = guests.pop(2)
print(f'I am sorry {removed_guest}, I have to uninvite you.')
removed_guest = guests.pop(3)
print(f'I am sorry {removed_guest}, I have to uninvite you.')

print(f'I am letting you know that {guests} are still invited to the dinner.')