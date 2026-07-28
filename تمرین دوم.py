# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 00:12:43 2026

@author: Sam-Tech
"""

#تمرین دوم

students=("علی","رضا","محمد","زهرا","علی")


#قسمت اول 
print(students)
    
#قسمت دوم
print(len(students))

#قسمت سوم 
for item in students:
    if students.index(item) == 2 :
       print(item)
 
#قسمت چهارم 

count=0
for item in students:
    if item == "محمد":
        count=count+1
        
if count>0:
    print("وجود دارد")
    
else:
    print("وجود ندارد")
    
    
#قسمت پنجم

print(students.count("علی"))


#قسمت ششم

for item in students:
    if item =="رضا":
    
       print(students.index(item))
       
#قسمت هفتم

for item in students:
    
        print(item)
        
#قسمت هشتم

for item in students:
    print(item)


#قسمت نهم

students=list(students)
students.append("sara")

#چالش

name=input("یک نام وارد کنید ")

for item in students:
    if name in students:
        print(students.index(name))
    else:
        print("این نام در تاپل وجود ندارد")






