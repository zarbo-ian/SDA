import cv2
import numpy as np
import pyautogui

cap = cv2.VideoCapture(0)
SCREEN_W, SCREEN_H = pyautogui.size()

# Calibration variables
calibration_points = []
homography = None

def mouse_callback(event, x, y, flags, param):
    global calibration_points
    if event == cv2.EVENT_LBUTTONDOWN and len(calibration_points) < 4:
        calibration_points.append((x, y))
        print("Corner selected:", (x, y))

cv2.namedWindow("Calibration", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Calibration", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
cv2.setMouseCallback("Calibration", mouse_callback)

# --- Calibration stage ---
print("Click on the 4 corners of the projected screen (TL, TR, BR, BL)")
while True:
    ret, frame = cap.read()
    if not ret:
        break

    # draw clicked points
    for pt in calibration_points:
        cv2.circle(frame, pt, 5, (0, 255, 0), -1)

    cv2.imshow("Calibration", frame)

    if len(calibration_points) == 4:
        pts_src = np.array(calibration_points, dtype=np.float32)
        pts_dst = np.array([[0,0], [SCREEN_W,0], [SCREEN_W,SCREEN_H], [0,SCREEN_H]], dtype=np.float32)
        homography, _ = cv2.findHomography(pts_src, pts_dst)
        print("Calibration complete!")
        break

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC to quit
        cap.release()
        cv2.destroyAllWindows()
        exit()

cv2.destroyWindow("Calibration")

# --- Detection stage ---
ret, prev_frame = cap.read()
prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
prev_gray = cv2.GaussianBlur(prev_gray, (21, 21), 0)

cv2.namedWindow("Detection", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Detection", cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    diff = cv2.absdiff(prev_gray, gray)
    thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)


    #Esta es la parte que juzga qué es una bola
    for contour in contours:
        area = cv2.contourArea(contour)
        if area < 200 or area > 5000:
            continue

        perimeter = cv2.arcLength(contour, True)
        if perimeter == 0:
            continue

        circularity = 4 * np.pi * (area / (perimeter * perimeter))
        if 0.7 < circularity < 1.2:
            (x, y, w, h) = cv2.boundingRect(contour)
            cx, cy = x + w // 2, y + h // 2

            # Draw circle in camera view
            cv2.circle(frame, (cx, cy), max(w,h)//2, (0,0,255), 2)

            # Map to screen space
            pts = np.array([[[cx, cy]]], dtype=np.float32)
            dst = cv2.perspectiveTransform(pts, homography)
            screen_x, screen_y = int(dst[0][0][0]), int(dst[0][0][1])

            if 0 <= screen_x < SCREEN_W and 0 <= screen_y < SCREEN_H:
                print(f"Ball inside screen at: {screen_x}, {screen_y}")
                pyautogui.click(screen_x, screen_y)

    cv2.imshow("Detection", frame)
    prev_gray = gray

    key = cv2.waitKey(1) & 0xFF
    if key == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()

