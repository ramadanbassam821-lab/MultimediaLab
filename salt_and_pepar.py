import cv2  # استدعاء مكتبة OpenCV لقراءة وعرض ومعالجة الصور

img = cv2.imread("example.jpg")  # قراءة الصورة من نفس الفولدر (بتترجع كمصفوفة بكسلات)

median_img = cv2.medianBlur(img, 3)  # تطبيق Median Filter ب نافذة 3x3 (لازم الرقم يكون فردي: 3, 5, 7...)

cv2.imshow("Original", img)  # عرض الصورة الأصلية
cv2.imshow("Median Filter", median_img)  # عرض الصورة بعد الفلتر
cv2.waitKey(0)  # انتظار الضغط على أي مفتاح قبل إغلاق النوافذ
cv2.destroyAllWindows()  # إغلاق كل نوافذ العرض وتنظيف الذاكرة