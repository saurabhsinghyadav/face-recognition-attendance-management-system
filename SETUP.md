# Setup Instructions

# 🚀 Two Ways to Run the Project

You can choose **one of the following methods**:

* ✅ **Option A — Fully Automated (Recommended)**
* ✅ **Option B — Manual Setup (Terminal only)**

Both methods are described below.

# ✅ OPTION A — FULLY AUTOMATED SETUP (Recommended)

**Simply double-click:** `bootstrap.bat`

This will automatically:

1. Download and install `uv.exe` inside your project folder
2. Create a virtual environment `.venv` with Python downloaded locally
3. Install all dependencies using `uv sync`
4. Automatically launch the application

After the first setup, whenever you want to run the project, **simply double-click:** `run.bat`.

## 📂 After first setup your project will look like:

frams/
├── uv.exe
├── .venv/
├── bootstrap.bat
├── run.bat
└── (rest of your project files)

## ⚠️ Important

> In this method, you **do NOT need to install Python or UV globally**.
> Everything is downloaded locally and managed inside your project.

This project uses **Tkinter** for the GUI, which will work automatically with the locally installed Python.

# ✅ OPTION B — MANUAL SETUP (Terminal Only)

## 🔧 Prerequisites (for manual setup)

You need:

* Python 3.12 or later
* UV package manager:
  https://github.com/astral-sh/uv
* MySQL Server running locally

## ⚙️ System Dependencies (Tkinter)

Tkinter is a **system-level dependency** and cannot be installed using pip.

### macOS (Homebrew)
```bash
brew install python-tk
```

### Ubuntu / Debian
```bash
sudo apt-get update
sudo apt-get install python3-tk
```

### Fedora / RHEL
```bash
sudo dnf install python3-tkinter
```

### Windows
Tkinter is already included in the official Python installer.

## 🗄️ MySQL Setup (Required)

Before running the project:

1. Start MySQL Server
2. Create the database:

```sql
CREATE DATABASE face_recognizer;
```

3. Update credentials if needed inside:

```
student.py
face_recognition.py
```

Default configuration:

```
username = root
password = your_password
```

## 🧪 Follow these steps:

### 1️⃣ Create virtual environment
```bash
uv venv --python 3.12
```

### 2️⃣ Activate virtual environment
**macOS/Linux**

```bash
source .venv/bin/activate
```

**Windows**
```cmd
.venv\Scripts\activate
```

### 3️⃣ Install dependencies
```bash
uv sync
```

### 4️⃣ Run the application
```bash
python login.py
```

## 📂 Project Structure
frams/
│
├── login.py                                   # Login interface for secure system access
├── main.py                                    # Dashboard and navigation between modules
├── student.py                                 # Student registration, database operations, and dataset creation
├── attendance.py                              # Attendance management, CSV import/export, and record viewing
├── train.py                                   # Face recognition model training using LBPH algorithm
├── face_recognition.py                        # Real-time face detection and automated attendance marking
├── developer.py                               # Developer information and project credits screen
├── help.py                                    # Help desk and user support interface
├── button.py                                  # Custom rounded button UI component for modern design
│
├── classifier.xml                             # Trained LBPH face recognition model file
├── haarcascade_frontalface_default.xml         # Haarcascade model for face detection
│
├── data/                                      # Stored dataset images of registered students
├── images/                                    # GUI assets including icons, backgrounds, and UI elements
│
├── bootstrap.bat                              # Automated first-time setup (uv + virtual environment + dependencies)
├── run.bat                                    # Quick run script to launch the app after setup
├── pyproject.toml                             # Project configuration and dependency management using uv
├── README.md                                  # Project overview, features, and documentation
├── QUICKSTART_UI.md                           # Visual guide explaining UI elements and interactions
├── SETUP.md                                   # Detailed setup and installation instructions (automatic + manual)
├── LICENSE                                    # MIT license file defining usage and distribution rights
└── .gitignore                                 # Files and folders excluded from version control (e.g., .venv, cache)

# 🔍 Troubleshooting

## ❓ UV Not Found (Manual Setup)
Install UV:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## ❓ Python Version Issues

Check version:
```bash
python --version
```

If needed:
```bash
uv venv --python 3.12
```

## ❓ OpenCV Face Module Error

If you get:
```
AttributeError: module 'cv2.face' has no attribute 'LBPHFaceRecognizer_create'
```

Install:
```bash
uv add opencv-contrib-python
```

## ❓ MySQL Connection Errors

Make sure:
* MySQL service is running
* Database is created
* Username and password are correct
* Port is not blocked

## ❓ Camera Not Opening

Check:
* Webcam permissions
* Close other apps using the camera
* Restart system

## ❓ Dataset or Training Issues

Ensure:
* Images exist inside `data/`
* Haarcascade XML file is present
* Camera is working correctly

## ❓ Module Not Found Errors

Activate environment and reinstall:
```bash
source .venv/bin/activate
# OR
.venv\Scripts\activate

uv sync
```

## ❓ Tkinter Errors
If you see:
```
ModuleNotFoundError: No module named '_tkinter'
```

Install Tkinter using your OS package manager.

# ⚙️ Configuration
You can customize:

* Face detection accuracy
* Recognition threshold
* Database credentials
* Dataset size
* Camera settings

Modify these files:
```
student.py
face_recognition.py
train.py
```

# 🧑‍💻 Development

Add new dependencies:
```bash
uv add package-name
```

Update dependencies:
```bash
uv sync
```

# 📊 Summary — Which file should you run?

| Scenario               | What to run     |
| ---------------------- | --------------- |
| First time / New PC    | `bootstrap.bat` |
| Every time after setup | `run.bat`       |
| Terminal users         | Follow Option B |

**End of SETUP.md**
