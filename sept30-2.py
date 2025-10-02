# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:32:02 2025

@author: hayhanenc
"""

### Make a greeting function that greets each person in a list
users_list = ['Bob','jIll','Jerry']

def greet_users(users):
    '''
    Accepts a list of users and greets them.
    '''
    for user in users:
        
        print(f'Greetings {user.title()}!')
        
    for i in range(len(users)):
        
        formatted_name = users[i].title()
        users[i] = formatted_name
        
        print(f'Greetings {user}!')
        
        
        
greet_users(users_list)

