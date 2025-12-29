# -*- coding: utf-8 -*-
"""
Created on Mon Dec 29 19:55:51 2025

@author: Sankar
"""

for i in range(10):
    print(i)
    
    
for i in range(10):
    if i!=0:
        even = False
        for j in range(1,i):
            if i%j == 0 and j != 1:
                even = True
        if even:
            print(f'{i} even number')
    