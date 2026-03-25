import cv2
import numpy as np

def nothing(x):
    pass

# Create a window for trackbars
cv2.namedWindow('Trackbars')

# Create trackbars for HSV lower bounds
cv2.createTrackbar('H_min', 'Trackbars', 0, 179, nothing)
cv2.createTrackbar('S_min', 'Trackbars', 0, 255, nothing)
cv2.createTrackbar('V_min', 'Trackbars', 0, 255, nothing)

# Create trackbars for HSV upper bounds
cv2.createTrackbar('H_max', 'Trackbars', 179, 179, nothing)
cv2.createTrackbar('S_max', 'Trackbars', 255, 255, nothing)
cv2.createTrackbar('V_max', 'Trackbars', 255, 255, nothing)

# Create trackbar for brightness adjustment
cv2.createTrackbar('Brightness', 'Trackbars', 0, 100, nothing)

# Create trackbar for contrast adjustment
cv2.createTrackbar('Contrast', 'Trackbars', 50, 100, nothing)

# Create trackbar to toggle filter on/off
cv2.createTrackbar('Filter_On', 'Trackbars', 1, 1, nothing)

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # Get trackbar positions
    h_min = cv2.getTrackbarPos('H_min', 'Trackbars')
    s_min = cv2.getTrackbarPos('S_min', 'Trackbars')
    v_min = cv2.getTrackbarPos('V_min', 'Trackbars')
    h_max = cv2.getTrackbarPos('H_max', 'Trackbars')
    s_max = cv2.getTrackbarPos('S_max', 'Trackbars')
    v_max = cv2.getTrackbarPos('V_max', 'Trackbars')
    brightness = cv2.getTrackbarPos('Brightness', 'Trackbars')
    contrast = cv2.getTrackbarPos('Contrast', 'Trackbars') / 50.0  # Scale to 0-2
    filter_on = cv2.getTrackbarPos('Filter_On', 'Trackbars')

    # Apply brightness and contrast
    adjusted = cv2.convertScaleAbs(frame, alpha=contrast, beta=brightness - 50)

    if filter_on:
        # Convert to HSV
        hsv = cv2.cvtColor(adjusted, cv2.COLOR_BGR2HSV)

        # Define lower and upper bounds
        lower = np.array([h_min, s_min, v_min])
        upper = np.array([h_max, s_max, v_max])

        # Create mask
        mask = cv2.inRange(hsv, lower, upper)

        # Apply mask
        result = cv2.bitwise_and(adjusted, adjusted, mask=mask)
    else:
        result = adjusted

    # Display frames
    cv2.imshow('Original', frame)
    cv2.imshow('Filtered', result)

    # Exit on 'q' key
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
cv2.destroyAllWindows()
