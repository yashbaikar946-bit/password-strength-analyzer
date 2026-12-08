# 🔐 Password Strength Analyzer

A Python and Flask-based cybersecurity web application that evaluates password strength through multiple validation and security checks.

## 📌 Project Overview

Password Strength Analyzer is an educational cybersecurity project designed to analyze password quality and identify common weaknesses.

The application evaluates passwords using character composition, length validation, common password detection, and predictable pattern detection.

It also provides a strength score and suggestions to help users understand password security.

## 🚀 Features

- Password length analysis
- Uppercase letter detection
- Lowercase letter detection
- Numeric digit detection
- Special character detection
- Common password detection
- Predictable pattern detection
- Password strength scoring (0–100)
- Strength classification (Weak, Fair, Good, Strong)
- Password improvement suggestions
- Automated unit testing
- Responsive web interface

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming logic |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | User interface and styling |
| Unittest | Automated testing |

## 📂 Project Structure

```text
Password-Strength-Analyzer/
│
├── app.py
├── password_checker.py
├── common_passwords.txt
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── css/
│       └── style.css
│
└── tests/
    ├── __init__.py
    └── test_password_checker.py
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Password-Strength-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Start the Flask application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## 🧪 Run Automated Tests

Execute the unit tests using:

```bash
python -m unittest discover -s tests -v
```

## 🔒 Security & Privacy

- The application does not intentionally store submitted passwords.
- Passwords are analyzed during the request and are not saved in a database.
- No password generator is included.
- Input validation is performed before analysis.
- The application uses a common password reference list to identify known weak passwords.

**Privacy Note:** Use dummy passwords for educational testing. Do not enter your actual personal passwords into demonstration applications.

## ⚠️ Limitations

- Password strength is calculated using a rule-based educational scoring system.
- Pattern detection covers selected predictable sequences, not every possible pattern.
- The common password list contains a limited set of entries.
- The score does not guarantee resistance against real-world attacks.

## 🎯 Project Objective

The objective of this project is to understand password security concepts, Python programming, Flask web development, input validation, and basic cybersecurity practices.

## 👨‍💻 Author

Cybersecurity Portfolio Project

## 📜 Disclaimer

This project is developed for educational and learning purposes. Its password strength score is a heuristic assessment and should not be treated as a guarantee of password security.
