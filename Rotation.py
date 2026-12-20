import cv2  # استدعاء مكتبة OpenCV

img = cv2.imread("example.jpg")  # قراءة الصورة
rows, cols = img.shape[:2]  # أبعاد الصورة (ارتفاع وعرض)

center = (cols / 2, rows / 2)  # تحديد مركز الدوران (منتصف الصورة)
angle = 180  # زاوية الدوران (موجب = عكس عقارب الساعة في OpenCV، سالب = مع عقارب الساعة)
scale = 1.0  # معامل التكبير/التصغير أثناء الدوران (1.0 يعني نفس الحجم)

M = cv2.getRotationMatrix2D(center, angle, scale)  # تجهيز مصفوفة الدوران 2x3
rotated_img = cv2.warpAffine(img, M, (cols, rows))  # تنفيذ التدوير على الصورة

cv2.imshow("Rotated", rotated_img)  # عرض الصورة بعد التدوير
cv2.waitKey(0)  # انتظار مفتاح
cv2.destroyAllWindows()  # إغلاق النوافذ