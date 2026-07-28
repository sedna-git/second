# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 11:00:01 2026

@author: Sam-Tech
"""

#تمرین چهارم 

book={"titel":"python",
      "author":"ahmadi",
      "publisher":"Danesh",
      "year":"2024",
      "pages":"350"}

#قسمت اول 
print(book)

#قسمت دوم

print("نام کتاب:",book.get('titel'))

#قسمت سوم 
count=0
for key in book.keys():
    count=count+1
print(count)


#قسمت پنجم 
book.update({"year":2025})

#قسمت ششم

book.pop("publisher")

#قسمت هفتم
print("کلید ها",":",book.keys())

#قسمت هشتم

print("مقادیر کلید ها",book.values())

#قسمت نهم

for item in book.items():
    print(item)

#چالش

student={"name":"sara",
          "last-name":"darabi",
          "age":"16",
          "field":"art",
          "score":"20"}

for item in student.items():
    print(item)

