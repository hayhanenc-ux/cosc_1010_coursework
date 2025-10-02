# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 13:47:10 2025

@author: hayhanenc
"""

def build_profile(lname,fname,**user_info):
    
    user_info['first'] = fname
    user_info['last'] = lname
    print(user_info)
    
build_profile('hayhanen','clara',major='mathematics')