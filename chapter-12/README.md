# Chapter 12 — Inheritance and Polymorphism | الوراثة وتعدد الأشكال

ملفات كود شرح الفصل الثاني عشر من كتاب Introduction to Programming Using Python (Daniel Liang) على قناة Baraa || Web Dev.

- الفيديو: العرض الأول (Premiere) يوم 2027-01-03 الساعة 01:22 بتوقيت Asia/Hebron
- قائمة تشغيل السلسلة: https://www.youtube.com/playlist?list=PLB2zsi9w9QOg
- السلايدات (PDF): https://drive.google.com/file/d/1yKH6asEe9OfOhqwmRFty0ljtkfOvAg7K/view?usp=drivesdk
- التمارين مع الحلول (PDF): https://drive.google.com/file/d/1_PQYPy01cZIf62R9fBEYRJ9TJu5eYlls/view?usp=drivesdk
- ملخص الفصل صفحة واحدة (PDF): https://drive.google.com/file/d/1RpwZjTbWBQYr2QD_VLsM6x_8m8raKLaF/view?usp=drivesdk

## أقسام الفصل
- 12.1 Introduction
- 12.2 Superclasses and Subclasses
- 12.3 Overriding Methods
- 12.4 The object Class
- 12.5 Polymorphism and Dynamic Binding
- 12.6 The isinstance Function
- 12.7 Case Study: A Reusable Clock
- 12.8 Class Relationships
- 12.9 Case Study: Designing the Course Class
- 12.10 Designing a Class for Stacks
- 12.11 Case Study: The FigureCanvas Class

## الملفات
- `GeometricObject.py` الصنف الأب: اللون والتعبئة و __str__ (12.2)
- `CircleFromGeometricObject.py` صنف الدائرة يرث من GeometricObject (12.2–12.3)
- `RectangleFromGeometricObject.py` صنف المستطيل يرث من GeometricObject (12.2–12.3)
- `TestCircleRectangle.py` الطرق الموروثة والمتخصصة معاً (12.2)
- `PolymorphismDemo.py` كائنات الأصناف الفرعية مكان الصنف الأب (12.5)
- `DynamicBindingDemo.py` اختيار الطريقة وقت التشغيل (12.5)
- `IsinstanceDemo.py` فحص isinstance قبل الاستدعاءات المتخصصة (12.6)
- `StillClock.py` ساعة قابلة لإعادة الاستخدام ترث من Canvas (12.7)
- `DisplayClock.py` عرض الساعة بواجهة رسومية (12.7)
- `Course.py` تصميم صنف المادة Course (12.9)
- `TestCourse.py` اختبار صنف Course (12.9)
- `Stack.py` المكدس بالتركيب Composition (12.10)
- `TestStack.py` اختبار المكدس (12.10)
- `FigureCanvas.py` لوحة أشكال ترث من Canvas (12.11)
- `DisplayFigures.py` عرض الأشكال بواجهة رسومية (12.11)
- `Triangle.py` مشروع صغير: المثلث يرث من GeometricObject

شغّل أي ملف بـ `python3 اسم_الملف.py` وجرّب تغيير القيم بنفسك.
الملفات اللي فيها GUI تفتح نافذة رسومية، فشغّلها على جهاز فيه شاشة.
