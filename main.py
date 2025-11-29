import cv2
import numpy as np

def apply_filter(image, ftype):
    img = image.copy()
    if ftype == 'red tint':
        img[:, :, :1 ] = 0 #Set green channel to 0 (Zero)
        img[:, :, :0] = 0 #Set blue channel to zero
    elif ftype == 'green tint':
        img[:, :, :0] = 0
        img[:, :, :2] = 0 #Sets the red channel to zero
    elif ftype == 'blue tint':
        img[:, :, :1] = 0
        img[:, :, :2] = 0
    elif ftype == 'sobel':
        gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        sobel_x = cv2.Sobel(gray_img, cv2.CV_64F, 1 , 0, ksize= 3)
        sobel_y = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize= 3)
        combined_sobel = cv2.bitwise_or(sobel_x.astype('uint8'), sobel_y.astype('uint8'))
        img = cv2.cvtColor(combined_sobel, cv2.COLOR_GRAY2BGR)
    elif ftype == 'canny':
        gray_img = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray_img, 100, 200)
        img = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    return img

img_path = 'imagin.jpeg'
image = cv2.imread(img_path)

if image is None:
    print('Error. Image not Found')
else:
    ftype = 'original'
    print('Press the following keys to apply filters')
    print('r - red tint')  
    print('g - green tint')
    print('b - blue tint')
    print('s - Sobel edge Detection') 
    print('c for Canny edge detection')
    print('q - quit')
    while True:
        img = apply_filter(image, ftype)
        cv2.imshow('Filtered Image', img) 
        key = cv2.waitKey(0) & 0xFF
        if key == ord('r'):
            ftype = 'red tint'
        elif key == ord('g'):
            ftype = 'green tint'
        elif key == ord('b'):
            ftype = 'blue tint'
        elif key == ord('s'):
            ftype = 'sobel'
        elif key == ord('c'):
            ftype = 'canny' 
        elif key == ord('q'):
            print('Exitting')
            break
        else:
            print('Invalid key')

cv2.destroyAllWindows()