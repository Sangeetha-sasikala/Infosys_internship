import cv2

zones = {
    "Zone A": (50,50,300,300),
    "Zone B": (350,50,600,300)
}

def check_zones(frame, boxes):

    counts = {"Zone A":0, "Zone B":0}

    for name,(x1,y1,x2,y2) in zones.items():

        cv2.rectangle(frame,(x1,y1),(x2,y2),(255,0,0),2)
        cv2.putText(frame,name,(x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,0,0),2)

    for box in boxes:

        bx1,by1,bx2,by2 = box
        cx = (bx1+bx2)//2
        cy = (by1+by2)//2

        cv2.circle(frame,(cx,cy),4,(0,0,255),-1)

        for name,(x1,y1,x2,y2) in zones.items():

            if x1 < cx < x2 and y1 < cy < y2:
                counts[name]+=1

        cv2.rectangle(frame,(bx1,by1),(bx2,by2),(0,255,0),2)

    return frame,counts