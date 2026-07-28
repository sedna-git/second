# -*- coding: utf-8 -*-
"""
Created on Mon Jul 27 23:47:59 2026

@author: Sam-Tech
"""

#تمرین یک #

shopping=["برنج","شیر","نان","تخم مرغ"]

#قسمت یک 

for product in shopping:
    print(product)
    
#قسمت دو 

shopping.append("ماست")


#قسمت سوم

shopping.remove("شیر")


#قسمت چهارم 
print(len(shopping))

#قسمت پنجم 
count=0
for i in shopping:
    if "برنج" in shopping:
        count=count+1
        
if count>0:
        print("وجود دارد")
        
else:
        print("وجود ندارد")


#قسمت ششم

print(shopping.sort())


#چالش 


product=input("نام یک کالا را وارد کنید ")

for item in shopping:
    if product in shopping:
        shopping.remove(product)
    else:
        print("نام کالا وجود نداشت اضافه شد ")

for i in shopping:
    print(i)



