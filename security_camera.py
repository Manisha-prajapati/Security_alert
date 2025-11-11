import cv2  #➡️ cv2 (OpenCV) लाइब्रेरी को इम्पोर्ट किया गया है ताकि कैमरा, इमेज और वीडियो प्रोसेसिंग की जा सके।
import winsound  #➡️ winsound लाइब्रेरी को इम्पोर्ट किया गया है ताकि अलार्म साउंड बजाया जा सके।

webcam = cv2.VideoCapture(0) #➡️ कंप्यूटर के डिफ़ॉल्ट कैमरे को एक्सेस करने के लिए VideoCapture ऑब्जेक्ट बनाया गया है।
while True:    #infinite loop
    _,im1 = webcam.read() # read the im1age from webcam
    _,im2 = webcam.read()
    diff = cv2.absdiff(im1,im2)  #difference between two frames
    cv2.imshow("Security Camera",im1)  #security camera window
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    gray = cv2.cvtColor(diff,cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray,(5,5),0) #blurring the image
    _,thresh = cv2.threshold(blur,20,255,cv2.THRESH_BINARY) #जहाँ मूवमेंट है वहाँ पिक्सेल सफेद (255) और बाकी काले (0) कर देता है।
    dilated = cv2.dilate(thresh,None,iterations=3) #increse the white area
    contours, _ = cv2.findContours(dilated,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    for contour in contours: #outlines the moving object
        if cv2.contourArea(contour) < 5000:
            continue
        x,y,w,h = cv2.boundingRect(contour)
        cv2.rectangle(im1,(x,y),(x+w,y+h),(0,255,0),2)
        winsound.Beep(2500,1000)
        cv2.imshow("Security Camera",im1)
webcam.release()
cv2.destroyAllWindows()


 
