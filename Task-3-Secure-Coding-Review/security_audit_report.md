# Secure Coding Review – Security Audit Report

## 1. Project Overview

**Project Name:** SecureCode Audit – Student Portal  
**Internship:** CodeAlpha Cyber Security Internship  
**Programming Language:** Python  
**Framework:** Flask  
**Security Tool:** Bandit 1.9.4

This project performs a security review of a sample Python Flask application. The objective is to identify potential security vulnerabilities, analyze their impact, and recommend secure coding practices.

## 2. Objectives

- Identify security vulnerabilities in Python applications.
- Perform static code analysis using Bandit.
- Conduct manual code inspection.
- Understand common application security risks.
- Recommend suitable remediation techniques.

## 3. Tools and Technologies

| Tool | Purpose |
|---|---|
| Python | Application development |
| Flask | Web application framework |
| Bandit | Static security analysis |
| VS Code | Code editor |

## 4. Methodology

The security review was performed using the following steps:

1. Developed a sample Flask application.
2. Installed and configured Bandit.
3. Executed static code analysis.
4. Generated a security scan report.
5. Manually reviewed the application code.
6. Identified potential vulnerabilities.
7. Prepared remediation recommendations.

## 5. Security Findings

### Finding 1: Hardcoded Password

**Bandit ID:** B105  
**Severity:** Low  
**Location:** app.py, line 7

**Description:**

The application contains a password directly inside the source code.

**Risk:**

Anyone with access to the source code may discover the credentials and misuse them.

**Recommendation:**

- Avoid storing passwords directly in source code.
- Store sensitive configuration in environment variables.
- Use secure password hashing for user authentication.

### Finding 2: Potential SQL Injection

**Bandit ID:** B608  
**Severity:** Medium  
**Location:** app.py, line 37

**Description:**

The application constructs an SQL query by concatenating user-provided input with a SQL statement.

**Risk:**

Unsafe query construction can create SQL injection vulnerabilities when such queries are executed against a database.

**Recommendation:**

- Use parameterized SQL queries.
- Avoid directly concatenating user input into SQL statements.
- Validate user input before processing it.

**Note:** The sample application constructs and displays the query but does not execute it against a database.

### Finding 3: Flask Debug Mode Enabled

**Bandit ID:** B201  
**Severity:** High  
**Location:** app.py, line 44

**Description:**

The Flask application runs with debug mode enabled.

**Risk:**

Exposing the interactive debugger in a production environment can reveal sensitive application information and create security risks.

**Recommendation:**

- Disable debug mode in production.
- Use a production-ready WSGI server.
- Keep debugging features restricted to local development.

## 6. Manual Code Review

Apart from the Bandit findings, manual inspection identified the following improvement areas:

### Improper Input Validation

The login route accepts username and password values without checking whether they are empty or meet expected input requirements.

**Recommendation:** Validate input on the server side and reject invalid or incomplete values.

### Insecure Credential Management

The application compares passwords against a hardcoded value.

**Recommendation:** Use a secure password hashing algorithm such as Argon2 or bcrypt and verify passwords using the corresponding verification function.

## 7. Bandit Scan Results

The Bandit static analysis tool identified three potential security issues.

| Severity | Number of Issues |
|---|---:|
| High | 1 |
| Medium | 1 |
| Low | 1 |
| **Total** | **3** |

The scan completed successfully with no files skipped.

## 8. Secure Coding Recommendations

The following practices are recommended:

1. Never store passwords or secret keys directly in source code.
2. Use parameterized SQL queries.
3. Validate and sanitize user inputs appropriately.
4. Disable debug mode in production.
5. Use secure password hashing algorithms.
6. Perform regular static code analysis.
7. Follow secure coding guidelines during development.

## 9. Conclusion

The Secure Coding Review successfully demonstrated how static analysis and manual code inspection can identify potential security weaknesses in Python applications.

Using Bandit, three security findings were detected: a hardcoded password, a potentially unsafe SQL expression, and Flask debug mode enabled.

The manual review also identified opportunities to improve input validation and credential management.

This project provided practical experience in identifying vulnerabilities, understanding their risks, and recommending appropriate security improvements.

## 10. Project Disclaimer

This project uses a sample application created for educational and cybersecurity training purposes. Testing was performed locally in a controlled environment.