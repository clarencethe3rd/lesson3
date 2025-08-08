import cv2
image1 = cv2.imread("images/eevee.png")
image2 = cv2.imread('images/pikachu.png')

'''image1_g = cv2.imread("images/pikachu.png",0)
cv2.imshow("image",image1_g)
cv2.waitKey(0)
cv2.destroyAllWindows()
#grayscaleing using adveraging pixel
(row,col) = image2.shape[0:2]
for i in range(row):
    for j in range(col):
        image2[i,j] = sum(image2[i,j]*0.33)
        
cv2.imshow("image1",image2)
cv2.waitKey(0)
cv2.destroyAllWindows()

#rotation of an image
image1 = cv2.imread("images/pikachu.png")
(rows,cols) = image1.shape[:2]
M = cv2.getRotationMatrix2D((cols/2,rows/2),45,1)
res = cv2.warpAffine(image1,M,(cols,rows))
cv2.imshow("image 2",res)
cv2.waitKey(0)
cv2.destroyAllWindows()

#edge detaction
img = cv2.Canny(image1,150,300)
img2 = cv2.Canny(image1,2500,6000)
cv2.imshow("image",img)
cv2.imshow("image1",img2)
cv2.waitKey(0)
cv2.destroyAllWindows()'''

hsv = cv2.cvtColor(image1,cv2.COLOR_BGR2HSV)
cv2.imshow("image",hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()
