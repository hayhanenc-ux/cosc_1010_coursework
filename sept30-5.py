# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:53:30 2025

@author: hayhanenc
"""

def create_plan(name,destination,*more_dest,**travel_details):
    
    
    travel_details['name'] = name
    travel_details['final destination'] = destination
    travel_details['additional'] = more_dest
    
    return travel_details

    
my_travel = create_plan('Jenny','Greece','Athens','Corfu',hotel='Grand Hotel',date='July 30')

print(my_travel)

