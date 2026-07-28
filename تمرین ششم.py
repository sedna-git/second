# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 21:57:19 2026

@author: Sam-Tech
"""

#تمرین ششم

#قسمت اول و دوم 
scores=list(map(int,input().split()))
    
  
   #قسمت سوم
sume=0
for i in scores:
    sume=sume+i
print("مجموع نمرات=",sume)

#قسمت چهارم

avg=0
avg=sume/5
print("میانگین نمرات:",avg)

#قسمت پنجم
print("کمترین نمره",min(scores))

print("بیشترین نمره",max(scores))

#چالش

scores=list(map(int,input().split()))

avg=0
sume=0
count=0
for i in scores:
    sume=sume+i
    count=count+1
avg=sume/count
print(avg)