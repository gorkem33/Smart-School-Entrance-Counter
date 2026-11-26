🎓 Smart School Entrance Counter

AI-Powered People Detection, Tracking & Line Crossing Counter

Smart School Entrance Counter is an open-source computer vision project designed to automatically count people crossing a virtual line in video footage.

The system combines YOLO object detection, ByteTrack multi-object tracking, and OpenCV to detect individuals, track their movements, and count entrance and exit events.

The long-term objective is to develop an affordable, automated, and privacy-conscious solution for monitoring pedestrian traffic at school entrances.

⸻

🎯 Project Objectives

* Detect people in video footage using artificial intelligence.
* Track individuals across consecutive frames.
* Count people crossing a virtual line.
* Distinguish between entrance (IN) and exit (OUT) movements.
* Display tracking IDs and counting statistics.
* Generate an annotated output video.
* Evaluate the system using pedestrian tracking datasets.
* Adapt the prototype for real-world school entrance monitoring.

⚙️ How It Works

The system follows five main steps:

1. Video Input

The application reads a prerecorded video using OpenCV.

2. Person Detection

A YOLO model detects people in each video frame.

3. Multi-Object Tracking

ByteTrack assigns temporary tracking IDs to detected individuals and tracks their movement across frames.

4. Virtual Line Crossing

A horizontal counting line is placed at a configurable position in the video.

When a tracked person crosses the line, the system determines the direction of movement.

5. Counting and Visualization

The system updates the IN and OUT counters and generates a video containing:

* Person detection bounding boxes
* Temporary tracking IDs
* Virtual counting line
* IN / OUT statistics
* Net crossing count

Example Output

=============================================
SMART SCHOOL ENTRANCE COUNTER
=============================================
People Entered : 125
People Exited  : 18
Net Count      : 107
Output Video   : output.mp4
=============================================

The numbers above are illustrative.

The net count is calculated as:

Net Count = Total IN − Total OUT

This value represents the difference between recorded crossing events, not necessarily the actual number of people inside the building.

⸻

🛠️ Technologies

Technology	Purpose
Python	Main programming language
YOLO11	AI-powered person detection
ByteTrack	Multi-object tracking
OpenCV	Video processing and visualization
NumPy	Numerical operations
GitHub Codespaces	Cloud-based development environment

The default detection model is yolo11n.pt.

⸻

📁 Project Structure

Smart-School-Entrance-Counter/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── MOT17/             # Local testing dataset
├── test.mp4           # Input video
├── output.mp4         # Processed video
└── yolo11n.pt         # Downloaded model weights

Note: The MOT17 dataset, videos, and model weights are excluded from version control.

⸻

🚀 Installation

1. Clone the Repository

git clone <YOUR_REPOSITORY_URL>
cd Smart-School-Entrance-Counter

Alternatively, open the repository directly in GitHub Codespaces.

2. Create a Virtual Environment

python -m venv .venv

Activate it on Linux or Codespaces:

source .venv/bin/activate

3. Install Dependencies

python -m pip install -r requirements.txt

The requirements.txt file contains:

ultralytics
opencv-python-headless
numpy

The headless version of OpenCV is used because GitHub Codespaces does not provide a conventional desktop graphical interface.

⸻

▶️ Usage

Run with a Test Video

Place a video named test.mp4 in the project directory.

Run:

python main.py --source test.mp4

The system processes the video and generates:

output.mp4

Change the Counting Line Position

By default, the counting line is positioned at 50% of the video height.

Move it upward:

python main.py --source test.mp4 --line-position 0.3

Move it downward:

python main.py --source test.mp4 --line-position 0.7

Change Detection Confidence

python main.py --source test.mp4 --confidence 0.5

Specify an Output File

python main.py --source test.mp4 --output results.mp4

⸻

📊 Testing with MOT17

The project uses the MOT17 Multi-Object Tracking Dataset for initial testing.

MOT17 contains pedestrian sequences suitable for evaluating person detection and tracking performance.

Official dataset:

https://motchallenge.net/data/MOT17/

Dataset Structure

An example sequence:

MOT17/
└── test/
    └── MOT17-14-SDP/
        ├── img1/
        │   ├── 000001.jpg
        │   ├── 000002.jpg
        │   └── ...
        └── seqinfo.ini

MOT17 sequences generally contain ordered image frames rather than MP4 files.

To use them with the current application, the frames must first be converted into a video.

Run the Counter

After converting the image sequence into test.mp4:

python main.py --source test.mp4 --line-position 0.5

The processed video will be saved as output.mp4.

Important: MOT17 is primarily designed for multi-object tracking evaluation. It does not directly measure school entrance counting accuracy.

⸻

📈 Current Features

Feature	Status
YOLO person detection	✅ Implemented
ByteTrack object tracking	✅ Implemented
Virtual counting line	✅ Implemented
IN / OUT counting	✅ Implemented
Configurable line position	✅ Implemented
Detection confidence adjustment	✅ Implemented
Annotated video output	✅ Implemented
MOT17 testing workflow	✅ Available
Live webcam support	🔄 Planned
Interactive counting line	🔄 Planned
CSV data export	🔄 Planned
Web dashboard	🔄 Planned
School entrance deployment	🔄 Planned

Implemented features refer to functionality included in the source code. Counting accuracy has not yet been formally validated.

⸻

⚠️ Known Limitations

The current version is an experimental prototype.

1. Tracking ID Changes

If a person temporarily disappears from view, the tracking algorithm may assign a new ID.

2. Repeated Crossings

The current implementation counts each tracking ID at most once per direction. This may prevent some duplicate counts but can also miss legitimate repeated crossings.

3. Crowded Environments

Overlapping people and temporary occlusions may affect detection and tracking accuracy.

4. Camera Position

The counting line is currently horizontal. Different camera angles may require alternative line configurations.

5. Entrance Direction

Movement from the top to the bottom of the image is currently interpreted as IN. The opposite direction is interpreted as OUT.

Actual entrance and exit directions depend on camera placement.

6. Occupancy Estimation

The net count is not a reliable occupancy measurement unless initial occupancy and all subsequent crossings are accounted for.

⸻

🔒 Privacy and Data Protection

The project is designed to count people without identifying them.

* No facial recognition is required.
* No personal identity database is used.
* Tracking IDs are temporary.
* Video processing can be performed locally.
* Student footage should not be uploaded to public repositories.
* Real-world deployment requires appropriate authorization and compliance with applicable privacy regulations.

The project aims to support anonymous pedestrian traffic analysis rather than individual student surveillance.

⸻

🗺️ Development Roadmap

Phase 1 — Video-Based People Counting

* Set up Python development environment.
* Integrate YOLO person detection.
* Integrate ByteTrack.
* Implement virtual line crossing.
* Add IN and OUT counters.
* Generate annotated MP4 output.

Phase 2 — Testing and Accuracy

* Evaluate counting performance on test videos.
* Compare predicted counts with manually recorded ground truth.
* Improve counting stability near the line.
* Reduce errors caused by tracking ID changes.
* Test different camera angles.

Phase 3 — Live Monitoring

* Add live camera support.
* Create an interactive web interface.
* Allow users to configure the counting line.
* Display real-time statistics.
* Export counting data.

Phase 4 — School Entrance Implementation

* Integrate an authorized school entrance camera.
* Evaluate performance during busy arrival periods.
* Develop a monitoring dashboard.
* Conduct privacy and security assessments.
* Prepare a deployment guide.

⸻

🌍 Potential Applications

* School entrance traffic monitoring
* Pedestrian flow analysis
* Building entrance counting
* Visitor traffic monitoring
* Computer vision education
* AI-based automation research

⸻

📌 Project Status

Current Stage: Video-Based Prototype

The initial detection, tracking, and line-crossing components have been implemented.

Testing and accuracy evaluation are ongoing.

The next development goal is to improve counting reliability and introduce live camera support.

⸻

📄 License

No license has been selected yet.

⸻

Smart School Entrance Counter

Computer Vision | Artificial Intelligence | Object Tracking | Educational Technology

Developing practical AI solutions for smarter educational environments.
