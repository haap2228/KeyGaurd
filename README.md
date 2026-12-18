# KeyGuard - Keylogger Detection Tool

A simple web app (Python + Flask) that scans the programs running on your computer
and warns you if any of them look like a keylogger.
It only **detects**. It never records anything you type.

## How to run
1. Install Python 3 from python.org
2. Open a terminal in this folder and run:
   ```
   pip install -r requirements.txt
   python app.py
   ```
3. Open http://127.0.0.1:5000 in your browser and click **Start Scan**.

## Try the safe demo
Run this harmless test program in another terminal (it only waits for 2 minutes):
```
python test_keylogger.py
```
Scan again: KeyGuard flags it as HIGH risk because its name contains "keylog".

## Project files
- `app.py` - detection rules, database and web pages
- `templates/` - the HTML pages
- `test_keylogger.py` - harmless program used for the demo
- `make_report.py` - creates the submission PDF
- `scan_history.db` - created automatically, stores scan history

## Limits
KeyGuard uses simple rules (names, libraries, folders). A flag does not always mean
danger, and a very well hidden keylogger may not be caught. Use antivirus as well.
