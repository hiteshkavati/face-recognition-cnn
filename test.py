import cv2
img = cv2.imread("test_image.jpg")  # Replace with any test image path
cv2.imshow("Test Window", img)
cv2.waitKey(0)
cv2.destroyAllWindows()