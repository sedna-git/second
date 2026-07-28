# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 10:42:55 2026

@author: Sam-Tech
"""

#تمرین سوم 

group1={"علی","زهرا","محمد","رضا"}
group2={"نگار","سارا","رضا","محمد"}

#قسمت اول 

print(group1,group2)

#قسمت دوم 

group1.add("امیر")

#قسمت سوم

group1.remove("زهرا")

#قسمت چهارم

print(len(group1))

#قسمت پنجم 

for name in group1:
    if "محمد" in group1:
        print("وجود دارد")
    else:
        print("وجود ندارد")

 
#قسمت ششم

print(group1.intersection(group2))


#قسمت هفتم

print(group1.union(group2))



#چالش 

numbers=[5,8,3,8,2,5,10,3,7]

print(set(numbers))





 