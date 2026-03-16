# import necessary libraries
import cv2
from PIL import Image
from util import get_limits

# define yellow color in BGR
yellow = [0, 255, 255]
red = [255, 255, 0]
# get the lower and upper limits for the yellow color
lower_limit, upper_limit = get_limits(yellow)

# capture video from the default webcam
webcam = cv2.VideoCapture(0)
while True:
    # read a frame from the webcam
    ret, frame = webcam.read()

    # convert the frame to HSV color space
    hsv_image = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    # create a mask for the yellow color
    mask = cv2.inRange(hsv_image, lower_limit, upper_limit)
    # display the mask
    cv2.imshow('mask', mask)

    # convert the mask to an Image object
    mask_ = Image.fromarray(mask)
    # get the bounding box of the yellow object
    bbox = mask_.getbbox()
    print(bbox)

    # if a bounding box is found, draw a rectangle around the object
    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 5)

    # if the frame is read correctly, display it
    if ret:
        cv2.imshow('frame_webcam', frame)
        # if the 'q' key is pressed, break the loop
        if cv2.waitKey(1) & 0xFF == ord('q'):  # press Q to quit
            break

# release the webcam and destroy all windows
webcam.release()
cv2.destroyAllWindows()