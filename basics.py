import cv2
import numpy as np

# مثال NumPy من الملف
array = np.array([1, 2, 3, 4, 5])
print("Sum:", np.sum(array))
print("Mean:", np.mean(array))
print("Squared:", array ** 2)

# مثال OpenCV من الملف (حط صورة example.jpg في نفس الفولدر)
image = cv2.imread("example.jpg")
if image is None:
    print("حط صورة باسم example.jpg في نفس الفولدر عشان تتعرض.")
else:
    cv2.imshow("Image Window", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    