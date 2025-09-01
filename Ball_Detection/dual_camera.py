import cv2
import numpy as np
import pyautogui

# Cameras
cam_front = cv2.VideoCapture(0)  # Facing screen
cam_side = cv2.VideoCapture(1)   # Side view

# Background subtractors
fgbg_front = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)
fgbg_side = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50)

# Example calibration for screen (you'd calibrate corners properly)
screen_pts = np.float32([[100,100], [500,100], [500,400], [100,400]])
target_pts = np.float32([[0,0], [1920,0], [1920,1080], [0,1080]])
H, _ = cv2.findHomography(screen_pts, target_pts)

def detect_ball(frame, fgbg):
    """Detect round moving object. Returns (cx, cy, radius) or None."""
    fgmask = fgbg.apply(frame)

    # Clean mask
    fgmask = cv2.medianBlur(fgmask, 5)
    contours, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for c in contours:
        area = cv2.contourArea(c)
        if area < 200:  # ignore tiny objects
            continue

        # Fit circle
        (x, y), radius = cv2.minEnclosingCircle(c)
        if radius < 5 or radius > 60:  # size filter
            continue

        # Roundness check
        perimeter = cv2.arcLength(c, True)
        if perimeter == 0:
            continue
        roundness = 4*np.pi*area/(perimeter*perimeter)
        if roundness > 0.6:  # 1.0 = perfect circle
            return int(x), int(y), int(radius)
    return None

while True:
    retA, frameA = cam_front.read()
    retB, frameB = cam_side.read()
    if not retA or not retB:
        break

    ballA = detect_ball(frameA, fgbg_front)
    ballB = detect_ball(frameB, fgbg_side)

    if ballA and ballB:
        # Map to screen coords
        pts = np.array([[ballA[0], ballA[1]]], dtype="float32")
        pts = np.array([pts])
        mapped = cv2.perspectiveTransform(pts, H)
        mx, my = int(mapped[0][0][0]), int(mapped[0][0][1])

        # Impact check: in side view, ball near screen plane (y > threshold)
        _, y_side, _ = ballB
        if y_side > 400:  # adjust threshold
            pyautogui.click(mx, my)
            print(f"Click at {mx},{my}")

    # Show cams
    cv2.imshow("Front Cam", frameA)
    cv2.imshow("Side Cam", frameB)

    if cv2.waitKey(1) == 27:  # ESC to quit
        break

cam_front.release()
cam_side.release()
cv2.destroyAllWindows()
