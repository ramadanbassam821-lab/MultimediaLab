import cv2  # استدعاء مكتبة OpenCV
import numpy as np  # استدعاء NumPy لإنشاء مصفوفة التحويل

img = cv2.imread("example.jpg")  # قراءة الصورة
rows, cols = img.shape[:2]  # استخراج عدد الصفوف (الارتفاع) والأعمدة (العرض)

tx, ty = 100, 50  # مقدار الإزاحة: 100 يمين على X و 50 لتحت على Y
# بناء مصفوفة إزاحة 2x3 (Affine Matrix)
M = np.float32([
    [1, 0, tx],  # إحداثي X الجديد = X القديم + tx
    [0, 1, ty]   # إحداثي Y الجديد = Y القديم + ty
])

translated_img = cv2.warpAffine(img, M, (cols, rows))  # تطبيق الإزاحة مع الحفاظ على نفس أبعاد الصورة

cv2.imshow("Translated", translated_img)  # عرض النتيجة
cv2.waitKey(0)  # انتظار مفتاح
cv2.destroyAllWindows()  # إغلاق النوافذ