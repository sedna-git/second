# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 11:39:48 2026

@author: Sam-Tech
"""

#تمرین پنجم

library= {
    "books":[
    ("python","ahmadi","2023"),
    ("network+","karimi","2022"),
    ("pythone","ahmadi","2023")],
    "subject":{"pythone","network","programming"}}

#قسمت اول
 
print(len(library["books"]))
#قسمت دوم 

print(library["books"][0])

#قسمت سوم 
print(library["books"][0][0])
#قسمت چهارم 
library["books"].append(("linux","sara","2024"))
#قسمت پنجم
library["subject"].add("scurity")

#قسمت ششم
print(len(library["subject"]))

#قسمت هفتم

for book in library["books"]:
   print(":عنوان",book[0]) 
   print(":نویسنده",book[1])
   print("سال:",book[2])
   
#قسمت هشتم 
print(library["subject"])

#قسمت نهم
if "python" in library["subject"]:
    print("موضوع وجود دارد")

else:
    print("موضوع وجود ندارد")
    

#قسمت دهم
print(library)


#چالش
library["manager"] = "ali ahmadi"
print(library)






