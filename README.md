# File Integrity Monitor (FIM)

A Python-based File Integrity Monitor that detects unauthorized file changes using SHA-256 hashing.

## Features

- SHA-256 File Hashing
- Recursive Directory Scanning
- Baseline Creation
- Baseline Updating
- Detects Added Files
- Detects Modified Files
- Detects Deleted Files
- Audit Logging
- Colored Terminal Output
- Interactive Menu

## Technologies Used

- Python 3
- hashlib
- os
- json
- datetime
- colorama

## Installation

```bash
pip install -r requirements.txt
```

## Run

```bash
python3 fim.py
```

## Project Structure

```
FIM_Project/
│
├── fim.py
├── hashes.json
├── fim_log.txt
├── README.md
└── requirements.txt
```

## Sample Output

```
Checking File Integrity...

[OK]         test.txt
[MODIFIED]   Documents/notes.txt
[ADDED]      file2.txt
[DELETED]    old.txt
```

## Author

Varada Raju
# Python-File-Integrity-Monitor
