# Secure Coding Review – Student Portal

A Python-based security auditing project developed as part of the CodeAlpha Cyber Security Internship.

## Project Overview

This project demonstrates how to identify and fix common security vulnerabilities in a Python Flask application using static code analysis and manual code review.

## Objectives

- Identify security vulnerabilities in Python applications.
- Perform static analysis using Bandit.
- Understand common web application security risks.
- Implement secure coding practices.
- Compare vulnerable and improved application code.

## Technologies Used

- Python
- Flask
- Bandit
- SQLite
- VS Code

## Project Structure

```text
Task-3-Secure-Coding-Review/
│
├── app.py
├── secure_app.py
├── bandit_report.txt
├── secure_bandit_report.txt
├── security_audit_report.md
└── README.md
```

## Vulnerabilities Identified

| Vulnerability | Bandit ID | Severity |
|---|---|---|
| Hardcoded Password | B105 | Low |
| Potential SQL Injection | B608 | Medium |
| Flask Debug Mode Enabled | B201 | High |

## Security Improvements

The secure version includes:

- Parameterized SQL queries.
- Password hashing.
- Server-side input validation.
- Debug mode disabled.

## Bandit Scan Results

| Application | Findings |
|---|---:|
| Original Application | 3 |
| Secure Application | 0 |

The improved application produced no issues in the Bandit scan. This does not guarantee complete security; manual testing is also necessary.

## How to Run

### 1. Install dependencies

```bash
python -m pip install flask bandit
```

### 2. Run the original application

```bash
python app.py
```

### 3. Run the secure application

```bash
python secure_app.py
```

### 4. Perform security analysis

```bash
bandit app.py
```

```bash
bandit secure_app.py
```

## Conclusion

This project provided practical experience in identifying security vulnerabilities, performing static code analysis, and applying secure coding practices to improve application security.

## Internship

CodeAlpha Cyber Security Internship

**Author:** Mugdha Patel
