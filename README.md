# System Resource Monitor

A beginner-friendly Python application that monitors CPU, Memory, Disk, and Network usage in real-time, logs data efficiently, and provides interactive visual analytics.

## 📊 Visual Preview
![Dashboard Screenshot](dashboard_screenshot.png)

## Key Features
- **Real-Time Speeds**: Tracks live network upload and download speeds in KB/s rather than cumulative boot-time bytes.
- **Cross-Platform Drive Detection**: Automatically detects your operating system and monitors the correct system drive (`C:\` on Windows, `/` on Linux/macOS).
- **High-Performance Logging**: Uses Python's built-in, lightweight `csv` module for lightning-fast, real-time data saving to `system_logs.csv`.
- **2x2 Analytics Dashboard**: Generates gorgeous visual subplots for CPU, Memory, Disk, and Network speed over time, utilizing actual timestamp tracking on the x-axis.
- **Integrated Console Control**: A clean CLI menu allows you to monitor metrics, clear log files, or plot graphs directly from the app.

## 📁 Repository Structure
```text
SystemResourceMonitor/
├── main.py            # Entry point; controls the interactive CLI menu
├── monitor.py         # Handles psutil resource gathering & real-time computations
├── logger.py          # Manages csv file appending and log erasing operations
├── graph.py           # Handles Pandas data parsing and Matplotlib grid plots
├── requirements.txt   # Third-party dependency definitions
└── README.md          # Project user guide & documentation
```

## Requirements
- Python 3
- Required libraries listed in `requirements.txt`

## Installation
1. Open a terminal.
2. Navigate to this project folder.
3. Install the dependencies by running:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the main script to open the dashboard menu:
```bash
python main.py
```

### Menu Options:
- **1. Start monitoring**: Begins tracking and printing live stats in the console every second. Press `Ctrl+C` to stop monitoring and safely return to the main menu.
- **2. Show graphs**: Renders a beautiful 4-panel visual dashboard displaying histories for CPU, Memory, Disk, and Network speed.
- **3. Clear logs**: Safely wipes the saved CSV file (`system_logs.csv`) so you can start a fresh logging session directly.
- **4. Exit**: Safely quits the application.
