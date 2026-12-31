
# System Health Monitor

A Python-based System Health Monitoring tool that checks system resources and generates health reports.

## Features

- Monitors free disk space.
- Checks folder size.
- Finds large files.
- Detects old files.
- Displays system health status.
- Shows results in different colors (Green, Yellow, Red).
- Saves health reports automatically.
- Maintains history of previous health checks.
- Displays history summary.

## Technologies Used

- Python
- JSON
- OS Module
- Datetime Module
- Argparse
- Psutil

## Project Structure

```text
System-Health-Monitor/
│
├── main.py
├── monitor.py
├── checks.py
├── config.py
├── config.json
├── history.py
├── README.md
└── requirements.txt
```

## Installation

Install the required library:

```bash
pip install psutil
```

## How to Run

Run the system health monitor:

```bash
python main.py
```

View previous health check history:

```bash
python main.py --summary
```

## Output

The program displays:

- Disk Space Status
- Folder Size Status
- Large Files Count
- Old Files Count
- History Saved Successfully

## Author

Python Developer | B.Tech AIML Student
