# Chapter 21 — Hashing: Implementing Dictionaries and Sets | الهاشينغ والقواميس والمجموعات

ملفات كود شرح الفصل الحادي والعشرين من كتاب Introduction to Programming Using Python (Daniel Liang) على قناة Baraa || Web Dev.

- الفيديو: العرض الأول (Premiere) يوم 2027-01-12 الساعة 01:22 بتوقيت Asia/Hebron
- قائمة تشغيل السلسلة: https://www.youtube.com/playlist?list=PLB2zsi9w9QOg
- السلايدات (PDF): https://drive.google.com/file/d/13N9eCGUO8gqHQkQgnPVEc9881FCEar82/view?usp=drivesdk
- التمارين مع الحلول (PDF): https://drive.google.com/file/d/1LOr_P_C7-L0TlkVBDX7eHNrlbOqDhCcg/view?usp=drivesdk
- ملخص الفصل صفحة واحدة (PDF): https://drive.google.com/file/d/1Xb9W4vTzvO3s3BazEDFThzUHVjwMj2Rg/view?usp=drivesdk

## أقسام الفصل
- 21.1 Introduction
- 21.2 What Is Hashing?
- 21.3 Hash Functions and Hash Codes
- 21.4 Handling Collisions Using Open Addressing
- 21.5 Handling Collisions Using Separate Chaining
- 21.6 Load Factor and Rehashing
- 21.7 Implementing a Map Using Hashing
- 21.8 Implementing a Set Using Hashing

## الملفات
- `HashBasics.py` جدول الهاش والمؤشر key % size والتصادمات (21.2)
- `HashFunctions.py` أكواد الهاش وهاش النصوص بالعدد 31 و __hash__ و __eq__ (21.3)
- `OpenAddressing.py` العنونة المفتوحة: خطي وتربيعي وهاش مزدوج وحذف بشاهد (21.4)
- `SeparateChaining.py` السلاسل المنفصلة وعامل الحمل وإعادة الهاش (21.5–21.6)
- `MyHashMap.py` خريطة (قاموس) مبنية بالهاشينغ (21.7)
- `MyHashSet.py` مجموعة مبنية بالهاشينغ: اتحاد وتقاطع وفرق (21.8)
- `WordCounter.py` مشروع صغير: عدّ الكلمات والكلمات الفريدة

شغّل أي ملف بـ `python3 اسم_الملف.py` وجرّب تغيير القيم بنفسك.
