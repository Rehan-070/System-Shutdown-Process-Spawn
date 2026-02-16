# ⚠️ System Shutdown & Process Spawn Demo (Educational Purpose Only)

A Python script demonstrating repeated executable spawning followed by a system shutdown command. This project is strictly for educational and cybersecurity awareness purposes.

---

## 🚀 Features

- 🔁 Launches its own executable multiple times
- 🖥️ Console-based execution
- 💻 Executes Windows shutdown command
- 📦 Packaged into .exe using PyInstaller

---

## 🧠 How It Works

1. The script runs a loop that starts its own executable 50 times.
2. After spawning multiple instances, it executes a Windows shutdown command.
3. The system shuts down after a short delay.

⚠️ This script can disrupt normal system operation.

---

## 🗂️ Project Files

shut.py  
shut.spec  

`shut.py`  - Main Python script  
`shut.spec` - PyInstaller configuration file  

---

## 🛠️ Requirements

Make sure you have **Python 3.x** installed.

Install PyInstaller using:

`pip install pyinstaller`

---

## ▶️ How to Build Executable

# generate executable using spec file  
`pyinstaller shut.spec`

The executable will be generated inside:

`dist/shut/shut.exe`

---

## ▶️ How to Run

# run python file  
`python shut.py`

OR

# run compiled executable  
`shut.exe`

⚠️ Warning: Running this will shut down your Windows system.

---

## 🧪 Example Behavior

- Multiple instances of the program may open.
- System executes shutdown command:
  
`shutdown /s /t 1`

- PC powers off almost immediately.

---

## 📚 Libraries Used

`os` - System and file execution commands  
`pyinstaller` - Convert Python script to executable  

---

## 🤝 Contributing

- Fork the repository
- Add safety confirmations
- Add execution limiter
- Convert into controlled system command demo
- Create a pull request

---

## 📜 License

This project is for educational purposes only.  
Use responsibly.

##  Author

Rehan Shaikh
