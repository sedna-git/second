# -*- coding: utf-8 -*-
"""
Created on Tue Jul 28 22:48:12 2026

@author: Sam-Tech
"""

#تمرین هشتم

students = ["علی","زهرا","محمد","رضا"]
#قسمت اول 

#قسمت دوم 
it = iter(students)

#قسمت سوم 
print(next(it))
print(next(it))
print(next(it))

#قسمت چهارم
for name in students:
    print(name)
    
    #تفاوت for &next
    #حلقه فور برای چاپ تمامی عضو ها یا تعدادی عضو مشخص استفاده مشود اما نکست یکی یکی جلو میرود و باید تنظیم شود .