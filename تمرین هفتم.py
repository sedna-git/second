# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 22:35:01 2026

@author: Sam-Tech
"""

#تمرین هفتم
scores=[12,18,9,20,15,7,19,14]

#قسمت اول
result=list(filter(lambda x:x>=10,scores))

#قسمت دوم
print(result)

#قسمت سوم

count=0
for i in result:
    count=count+1
print(count)

#چالش

numbers=[5,8,11,14,17,20,23]

even=list(filter(lambda x:x%2==0,numbers))
print("اعداد زوج:",even)

