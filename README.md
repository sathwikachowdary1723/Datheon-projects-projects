 Python Automation & Application Development Projects

 Project Overview

This repository contains four Python-based projects developed as part of the **Datheon – AI Systems & Automation Training Program.

The projects focus on developing practical programming skills using Python, including game development, financial data processing, file management, and rule-based chatbot development.

Each project demonstrates the use of Python fundamentals, built-in libraries, logical problem-solving, and automation techniques.

 Project Objectives

- Develop practical applications using Python.
- Understand programming concepts such as loops, functions, conditions, and data structures.
- Work with files, directories, and external datasets.
- Implement automation to simplify repetitive tasks.
- Develop interactive command-line applications.

Technologies Used

- Programming Language: Python 3
- IDE: Visual Studio Code / PyCharm
- Libraries and Modules:
  - `random`
  - `csv`
  - `os`
  - `shutil`
  - `pathlib`
  - `re`
  - `json`

 Projects Included

1. Hangman Word Guessing Game (Console)

Description:

A terminal-based word guessing game where users attempt to identify a hidden word by guessing one letter at a time.

Key Features:
- Random selection of hidden words.
- Maximum of six incorrect attempts.
- Displays masked words with correctly guessed letters.
- Tracks previously guessed letters.
- Prevents duplicate guesses and unnecessary penalties.
- Displays ASCII-based hangman graphics.
- Shows winning and losing messages.

Technologies: Python 3, Random Module, String Manipulation.

Expected Output:An interactive console game with victory or defeat messages.

---

 2. Stock Portfolio Performance Tracker

Description:

A Python-based investment tracking utility that calculates portfolio value and monitors the performance of different stock holdings.

Key Features:
- Accepts stock ticker symbols.
- Allows users to enter purchase prices and share quantities.
- Retrieves current stock prices using a sample dataset or live financial data.
- Calculates total invested capital.
- Calculates current market value.
- Displays percentage gain or loss for each stock.
- Generates a portfolio performance summary.
- Saves portfolio results into a CSV file.

Technologies: Python 3, CSV Module, File Handling, Financial Data.

Expected Output:A formatted portfolio summary displayed in the terminal and a generated `portfolio_summary.csv` file.

---

 3. Automated File Organizer & Cleanup Utility

Description:

A desktop automation utility that organizes files in cluttered directories, such as the Downloads folder, by identifying their file extensions and moving them into appropriate category folders.

Key Features:
- Scans files inside a selected directory.
- Identifies file extensions automatically.
- Creates category-based folders dynamically.
- Organizes documents, images, videos, archives, and code files.
- Moves files using Python file-handling libraries.
- Handles permission errors and file naming conflicts.
- Displays a summary of completed operations.

Technologies: Python 3, OS Module, Shutil Module, Pathlib.

Expected Output: An organized directory structure with files sorted into their respective folders and execution summary.

Example Folder Structure:

```text
Downloads/
│
├── Documents/
│   ├── report.pdf
│   └── notes.docx
│
├── Images/
│   ├── photo.jpg
│   └── image.png
│
├── Videos/
│   └── video.mp4
│
├── Archives/
│   └── project.zip
│
└── Code/
    └── program.py
```

---

4. Rule-Based Interactive Terminal Assistant / Chatbot

Description:

A rule-based conversational assistant designed to respond to user queries using predefined keywords, regular expressions, and stored question-and-answer data.

Key Features:
- Accepts user queries through the terminal.
- Identifies user intentions using keywords and regular expressions.
- Provides responses based on predefined rules.
- Handles greetings and general queries.
- Answers business-hours and product-related FAQs.
- Uses JSON data to store frequently asked questions and responses.
- Provides fallback responses for unrecognized queries.
- Supports exit commands such as `bye`, `exit`, and `quit`.

Technologies:Python 3, Regex Module, JSON Module, String Processing.

Expected Output:An interactive terminal chatbot that identifies user queries and provides relevant responses.

 Installation and Setup

 Step 1: Install Python

Download and install Python 3 from:

https://www.python.org/downloads/

Verify the installation:

```bash
python --version
```

### Step 2: Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate into the project folder:

```bash
cd <project-folder>
```

Step 3: Open in Visual Studio Code

```bash
code .
```

 Step 4: Run the Projects

Execute the required Python file from the VS Code terminal.

```bash
python hangman.py
```

```bash
python portfolio.py
```

```bash
python organizer.py
```

```bash
python chatbot.py
```

Note: Run each command separately. Make sure the required datasets and supporting files are available in the appropriate project directories.

 Suggested Repository Structure

```text
Python-Projects/
│
├── Hangman-Game/
│   └── hangman.py
│
├── Stock-Portfolio-Tracker/
│   ├── portfolio.py
│   └── portfolio_summary.csv
│
├── File-Organizer/
│   └── organizer.py
│
├── Terminal-Chatbot/
│   ├── chatbot.py
│   └── faq.json
│
└── README.md
```

 Learning Outcomes

Through these projects, the following skills are developed:

- Python programming fundamentals.
- Problem-solving and logical thinking.
- File and directory management.
- Working with CSV and JSON data.
- Data processing and calculations.
- Exception handling and error management.
- String manipulation and regular expressions.
- Building interactive command-line applications.
- Basic desktop automation.

 Future Enhancements

- Add a graphical user interface (GUI) to the applications.
- Improve stock tracking with additional financial data sources.
- Add scheduling and automated backup features to the file organizer.
- Enhance the chatbot with AI-based natural language processing.
- Improve game functionality with additional difficulty levels.

Author

Name:[GATTAMANENI VENKATA SATHWIKA CHOWDARY]

Program:Datheon – AI Systems & Automation Training Program

Domain: Python Programming and Automation

 Conclusion

These four projects provide practical experience in Python programming and application development. They demonstrate how Python can be used to build interactive games, process financial information, automate file management, and develop conversational assistants.

The projects strengthen programming fundamentals and provide a foundation for developing more advanced software applications and automation solutions.