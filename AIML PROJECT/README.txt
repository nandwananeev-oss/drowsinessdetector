========================================================================
PROJECT: DROWSINESS DETECTION SYSTEM
========================================================================

1. OVERVIEW
------------------------------------------------------------------------
The Driver Drowsiness Detection System is a safety technology designed to 
prevent accidents caused by driver fatigue. It utilizes a standard webcam 
and Artificial Intelligence (Computer Vision) to monitor the driver's eyes 
in real-time. If the system detects that the eyes are closed for a 
specific duration, it triggers a sound alarm and a visual warning to alert 
the driver.

2. INSTALLATION
------------------------------------------------------------------------
To run this project on your local machine, follow these simple steps:

Step 1: Install Python
   Ensure you have Python installed (version 3.7 or higher is recommended).

Step 2: Install Required Libraries
   Open your Command Prompt (Windows) or Terminal (Mac/Linux) and run the 
   following command to install the necessary tools:
   
   pip install opencv-python mediapipe numpy

Step 3: Run the Application
   Navigate to the project folder and execute the script:
   
   python main.py

3. FEATURES
------------------------------------------------------------------------
- Real-Time Tracking: Monitors facial landmarks instantly using MediaPipe.
- Audio Alert: Uses the system's built-in Beep sound (no external speakers 
  or files required).
- Visual Alert: Displays a large red "WAKE UP!" warning on the screen.
- Lightweight: Runs smoothly on standard laptops without needing a GPU.
- Privacy Safe: Processes video locally; no data is sent to the cloud.

4. PROJECT STRUCTURE
------------------------------------------------------------------------
DrowsinessDetector_Project
drowsinessdetector.py            
README.txt        
REPORT.txt   

5. CODE LOGIC REVIEW
------------------------------------------------------------------------
The application runs in a continuous loop using the following logic:

A. Initialization:
   - Loads the MediaPipe FaceMesh model.
   - Initializes the webcam.

B. Frame Processing:
   - Captures a frame and flips it (mirror view).
   - Converts the image to RGB (required by MediaPipe).

C. Eye Tracking (The Math):
   - The system extracts specific landmark points on the face:
     * Left Eye: Top Eyelid (Point 159) vs Bottom Eyelid (Point 145)
     * Right Eye: Top Eyelid (Point 386) vs Bottom Eyelid (Point 374)
   - It calculates the Euclidean Distance between these top and bottom points.

D. Drowsiness Detection:
   - Threshold Rule: If the vertical distance between eyelids is less than 
     0.015 (indicating closure), the system assumes the driver is drowsy.
   - Action: It triggers `winsound.Beep()` and overlays warning text.

6. ERROR HANDLING
------------------------------------------------------------------------
- Platform Check: The code wraps the `import winsound` in a try-except 
  block. If the code is run on Mac/Linux (where winsound doesn't exist), 
  it won't crash; it will simply skip the sound.
- Camera Check: If the webcam fails to open or read a frame, the loop 
  uses `continue` to skip the bad frame rather than crashing the program.
- Face Detection: Checks `if results.multi_face_landmarks` exists before 
  trying to access points, preventing errors if no face is visible.

7. EXAMPLE OUTPUT
------------------------------------------------------------------------
Case 1: Eyes Open
- Screen Text: "Status: Active" (Green Color)
- Sound: Silent

Case 2: Eyes Closed
- Screen Text: "WAKE UP!" (Red Color)
- Screen Text: "DROWSINESS DETECTED"
- Sound: Continuous Beeping (Beep... Beep... Beep...)

========================================================================
END OF DOCUMENT
========================================================================