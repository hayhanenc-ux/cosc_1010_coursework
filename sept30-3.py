# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:36:46 2025

@author: hayhanenc
"""

def make_pizza(size,*all_toppings):
    
    print(f'You ordered the following on your {size} pizza:')
    
    for topping in all_toppings:
        print(f'\t {topping}')
        
    

make_pizza('medium','pepperoni','olives','NO CHEESE','EXTRA SAUCE')