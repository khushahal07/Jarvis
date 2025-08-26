import cv2

print("Testing camera access...")
cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("Error: Could not open camera")
    print("Please make sure to:")
    print("1. Grant camera permissions to Terminal/VS Code in System Preferences > Security & Privacy > Privacy > Camera")
    print("2. Make sure no other application is using the camera")
    exit(1)

print("Camera opened successfully!")
ret, frame = cam.read()

if ret:
    print("Successfully captured frame")
    print(f"Frame shape: {frame.shape}")
else:
    print("Failed to capture frame")

cam.release()
print("Camera test completed")
