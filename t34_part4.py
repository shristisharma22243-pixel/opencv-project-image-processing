import cv2
import numpy as np

images = ["images.jpg","my photo.jpg","car.jpg"]

edge_list=[]

for file in images:

    img=cv2.imread(file)

    gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

    blur=cv2.GaussianBlur(gray,(5,5),0)

    _,th=cv2.threshold(blur,0,255,
                       cv2.THRESH_BINARY+cv2.THRESH_OTSU)

    contours,_=cv2.findContours(th,
                                cv2.RETR_EXTERNAL,
                                cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:

        if cv2.contourArea(cnt)<150:

            (x,y),r=cv2.minEnclosingCircle(cnt)

            cv2.circle(img,(int(x),int(y)),int(r)+5,(0,0,255),2)

    edge=cv2.Canny(gray,100,200)

    edge=cv2.cvtColor(edge,cv2.COLOR_GRAY2BGR)

    edge=cv2.resize(edge,(300,300))

    edge_list.append(edge)

    cv2.imshow(file,img)

top=np.hstack((edge_list[0],edge_list[1]))
bottom=np.hstack((edge_list[2],
                  np.ones((300,300,3),dtype=np.uint8)*255))

final=np.vstack((top,bottom))

cv2.imshow("All Edge Images",final)

cv2.imwrite("Final_Edges.jpg",final)

cv2.waitKey(0)
cv2.destroyAllWindows()