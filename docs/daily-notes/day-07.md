DAY 7 — Preserve Alert History
1. The problem
Initially, we used:
with open("logs/alerts.log", "w") as file:


But there was a problem.

Every time we executed the detector, the previous contents of the file were erased.

Imagine:
Execution	Alerts
First	2
Second	2
Third	2


With write mode, only the latest 2 alerts would remain.

We don't want that!
2. Understanding file modes
Python provides different file-opening modes.
Mode	Purpose	Behaviour
"r"	Read	Reads existing content
"w"	Write	Overwrites existing content
"a"	Append	Adds content at the end


Remember:
- r = Read
- w = Wipe previous content and write
- a = Add new content
3. Our implementation
We changed the code in:
src/detector.py

Previous code:
with open("logs/alerts.log", "w") as file:


Updated code:
with open("logs/alerts.log", "a") as file:


Now the system preserves previous alerts.
4. Testing our implementation
We executed:
python3 src/detector.py

Then executed it again.

Finally:
cat logs/alerts.log

Our output:
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected
CRITICAL ALERT: Database connection failed
WARNING ALERT: High memory usage detected

5. What did we achieve?
Our alert history now preserves previous records.

If:
- First execution generates 2 alerts.
- Second execution generates 2 alerts.
- Third execution generates 2 alerts.
Total alerts = 6
6. Important Linux commands
Command	Purpose
pwd	Shows current directory
ls	Lists files and folders
ls -R	Lists files recursively
cd	Changes directory
cat	Displays file contents
mkdir	Creates a directory
touch	Creates an empty files

Day 7 revision questions
1. What is the difference between "w" and "a"?
2. Why should monitoring systems preserve alert history?
3. Which command displays the contents of a file?
4. If a file contains 100 alerts and we append 5 more, how many alerts will it contain?
