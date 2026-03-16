import cv2
from PIL import Image
from util import get_limits

yellow = [0, 255, 255]
lower_limit, upper_limit = get_limits(yellow)

webcam = cv2.VideoCapture(0)
while True:
    ret, frame = webcam.read()

    hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv_image, lower_limit, upper_limit)
    cv2.imshow('mask', mask)

    mask_ = Image.fromarray(mask)
    bbox = mask_.getbbox()
    print(bbox)

    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 5)

    if ret:
        cv2.imshow('frame_webcam', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):  # press Q to quit
            break

# clean up
webcam.release()
cv2.destroyAllWindows()