MOOD JOURNAL ANALYSER
=====================

A Python terminal project that lets you:
1. Save a daily journal entry with a mood score from 1 to 5.
2. Add tags to each entry.
3. Store entries and dates in journal_data.json automatically.
4. Calculate the average mood for the last 7 days.
5. Find common tags on good days (mood 4-5) and difficult days (mood 1-2).
6. Create a line chart of mood over time.
7. Estimate positive, negative, or neutral sentiment from the entry text using TextBlob.

HOW TO OPEN AND RUN IN VS CODE
------------------------------
1. Extract the ZIP file.
2. Open VS Code.
3. Select File > Open Folder.
4. Choose the extracted folder named Mood_Journal_Analyser.
5. Open Terminal > New Terminal.
6. Install the required packages by running:

   py -m pip install -r requirements.txt

   If 'py' does not work, try:
   python -m pip install -r requirements.txt

7. Run the program:

   py main.py

   If 'py' does not work, try:
   python main.py

IMPORTANT
---------
- Open and run main.py. Do not run requirements.txt.
- journal_data.json is created automatically when you save your first entry.
- mood_trend.png is created when you choose option 4.
- If TextBlob is unavailable, install the packages again using requirements.txt.
- The weekly summary uses today and the previous 6 days.
- Adding another entry for a date replaces the previous entry for that date.
