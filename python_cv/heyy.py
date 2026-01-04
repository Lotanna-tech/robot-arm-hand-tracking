import cv2
import mediapipe as mp
import serial
import time
import math

# UART setup
ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)
time.sleep(2)

# MediaPipe Hands
mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Video capture
cap = cv2.VideoCapture(0)

# For smoothing (optional)
prev_base_angle = 90
prev_arm_angle = 90

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    if results.multi_hand_landmarks:
        hand_lms = results.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand_lms, mp_hands.HAND_CONNECTIONS)
        
        h, w, _ = frame.shape
        
        # OPTION 1: Wrist for base, middle finger MCP for arm (RECOMMENDED)
        wrist_x = int(hand_lms.landmark[0].x * w)
        middle_mcp_y = int(hand_lms.landmark[9].y * h)
        
        base_angle = int((wrist_x / w) * 180)
        arm_angle = int((middle_mcp_y / h) * 180)
        
        # OPTIONAL: Add smoothing to reduce jitter
        base_angle = int(0.7 * base_angle + 0.3 * prev_base_angle)
        arm_angle = int(0.7 * arm_angle + 0.3 * prev_arm_angle)
        prev_base_angle = base_angle
        prev_arm_angle = arm_angle
        
        # Clamp angles to valid range (0-180 for most servos)
        base_angle = max(0, min(180, base_angle))
        arm_angle = max(0, min(180, arm_angle))
        
        # Send to MCU
        ser.write(f"0,{base_angle}\n".encode())  # Base servo
        ser.write(f"1,{arm_angle}\n".encode())   # Arm servo
        
        # Display angles on screen for debugging
        cv2.putText(frame, f"Base: {base_angle}°", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.putText(frame, f"Arm: {arm_angle}°", (10, 70), 
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Draw visual indicators
        cv2.circle(frame, (wrist_x, int(hand_lms.landmark[0].y * h)), 10, (0, 255, 0), -1)
        cv2.circle(frame, (int(hand_lms.landmark[9].x * w), middle_mcp_y), 10, (0, 0, 255), -1)

    cv2.imshow("Hand Tracking - Base: X pos, Arm: Y pos", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()