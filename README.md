# Face Recognition Attendance Management System (FRAMS)
Developed using **Python, Machine Learning, OpenCV, and MySQL**. It utilizes **Local Binary Pattern Histogram (LBPH)** for face recognition and **Haarcascade** for face detection to automatically record student attendance. The GUI is built with **Tkinter**, and MySQL is used to manage the database. This system eliminates manual attendance processes and enhances accuracy, automation, and efficiency in academic institutions.

## 🚀 Features

* 🎯 **Automated Attendance** using real-time face recognition
* 🧠 **LBPH-based recognition** for reliable and fast predictions
* 👁️ **Haarcascade face detection** for accurate face localization
* 🗂️ **Student Registration** with image capture
* 📊 **Attendance tracking** with date and time
* 💾 **MySQL database integration** for structured data storage
* 🖥️ **Interactive GUI** built with Tkinter
* 🔄 **CSV import/export** for attendance reports
* 📸 **Dataset generation** using OpenCV
* ⚡ **Fast training and prediction pipeline**
* 🧩 **Modular architecture** for scalability
* 🔐 **Secure and efficient attendance workflow**

## 🧰 Technologies and Libraries Used

* **Python 3.12+**
* **Tkinter** – GUI development
* **OpenCV** – Face detection and recognition
* **Pillow (PIL)** – Image processing
* **NumPy** – Numerical operations
* **MySQL** – Database management
* **LBPH Algorithm** – Face recognition
* **Haarcascade Classifier** – Face detection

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


## ⚙️ Setup
**Refer `SETUP.md` file.**

## 🔄 Workflow

1. **Login**

   * Secure login access to the system

2. **Student Registration**

   * Enter student details
   📘 Current Course Information
      Course
      Department
      Year
      Semester
   👨‍🎓 Class Student Information
      Student ID (UNIQUE)
      Name
      Section
      Roll number
      Gender
      DOB (DD.MM.YYYY)
      Email
      Phone
      Address
      Teacher
   ⚠️ Important Rules
      ✔ Student ID must be unique
      ✔ Never change Student ID after training
      ✔ This ID links face → database
      Because your dataset naming uses:
      data/user.<id>.<image_number>.jpg
      So Student ID = Face identity.

   Choose: 👉 Take Photo Sample

   This tells the system:
      ✔  Student has dataset images.
      👉 Click Save
   Data is stored in MySQL

3. **Dataset Creation**
   Now, Capture Student Images

   Now click: 👉 Take Photo Sample button.
      Camera starts
      Face detection starts
      📸 Images are captured
      The system captures:

      ✔ 200 grayscale face images
      ✔ Cropped automatically

      Saved inside: data/
      Format: data/user.<student_id>.<image_number>.jpg
      This links dataset → student.

   * Images stored in dataset folder

4. **Train Model**

   * Train LBPH face recognizer

      Go back to Dashboard.
      Click: 👉 Train Data
      Now the model knows student faces.

5. **Face Recognition**

   * Real-time recognition through camera

6. **Mark Attendance**

   * Automatically record attendance
      Click: 👉 Take Attendance
      Press Esc buttton when it shows your details.
      Attendance Marked Successfully.

7. **Attendance Reports**

   * Export or view records

## 🧠 How It Works

### 1️⃣ Face Detection
Uses **Haarcascade classifier** to detect faces from webcam input.

### 2️⃣ Feature Extraction
Captures grayscale facial images and prepares them for model training.

### 3️⃣ Face Recognition
Uses **Local Binary Pattern Histogram (LBPH)** to compare faces with stored dataset.

### 4️⃣ Attendance Marking
Matches student identity and stores:

* ID
* Name
* Department
* Date
* Time
* Status

## 📊 Technical Stack

* **Machine Learning** – LBPH algorithm
* **Computer Vision** – OpenCV
* **Database** – MySQL
* **GUI** – Tkinter
* **Image Processing** – Pillow
* **Numerical Computing** – NumPy

## 🎯 Important Tips (From Your Code)
      ✔ Lighting
      Good lighting improves accuracy.

      ✔ Face angles
      Move head slightly during capture.

      ✔ Avoid glasses or masks.
      ✔ Retrain model after:

      Adding new students.
      Updating dataset.
         ⚠️ Common Mistakes
         ❌ Changing Student ID
         This breaks dataset mapping.

         ❌ Not training after new student
         Model will not recognize new faces.

         ❌ Poor lighting
         Recognition accuracy drops.

         ❌ Not capturing enough images.

## 💡 How Face → Student Mapping Works in Your System

      Student ID links everything.
      Database → Student ID
      Dataset → user.<ID>.jpg
      Model → trained on ID
      Recognition → predicts ID
      Attendance → stored using ID


## 🛠️ Troubleshooting

### ❓ ModuleNotFoundError: No module named PIL
```bash
pip install pillow
```

### ❓ cv2.face not found
```bash
pip install opencv-contrib-python
```

### ❓ Database errors

* Check MySQL service is running
* Verify username and password
* Ensure database and tables exist

## 🎯 Advantages

* Eliminates manual attendance
* Improves accuracy and efficiency
* Saves time and resources
* Prevents proxy attendance
* Scalable and customizable

## 📜 License
MIT License – Free to use, modify, and distribute.

## 🤝 Contributing
Contributions are welcome!
Feel free to open issues or submit pull requests.

## ❤️ Credits
Built with ❤️ using **Python, Machine Learning, and Computer Vision**.

## Author
**Saurabh Singh Yadav**
