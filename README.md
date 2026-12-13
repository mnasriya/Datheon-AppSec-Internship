
# Datheon AppSec Internship – Task 1

## IDOR Vulnerability Discovery and Remediation

### Project Overview

This project demonstrates an Insecure Direct Object Reference (IDOR) vulnerability, also known as Broken Object Level Authorization (BOLA), in a simulated Flask API.

The project focuses on identifying unauthorized access to user records and implementing proper authorization checks.

### Objectives

- Understand IDOR and BOLA vulnerabilities.
- Perform API testing using Postman.
- Identify missing authorization checks.
- Implement authentication and authorization.
- Verify the security improvements.

### Technologies Used

- Python 3.11
- Flask
- Postman
- Visual Studio Code

### Test Environment

A local API with two fictional users:

| User | ID |
|---|---|
| Alice | 101 |
| Bob | 102 |

### API Endpoint

`GET /api/user/{user_id}`

### Security Test Results

| Test Case | HTTP Status | Result |
|---|---|---|
| Request without authentication | 401 | Passed |
| Alice accessing Bob's record | 403 | Passed |
| Alice accessing her own record | 200 | Passed |

### Security Improvements

- Added bearer-token authentication for demonstration.
- Implemented object-level authorization.
- Prevented unauthorized access to other user records.
- Verified legitimate and unauthorized requests.

### Project Structure

```text
Datheon_AppSec_Internship/
│
├── app.py
├── vulnerable_app.py
├── README.md
├── IDOR_Report.md
└── screenshots/
```

### Learning Outcomes

- API security fundamentals
- IDOR/BOLA vulnerability identification
- Postman API testing
- Authentication and authorization
- Security remediation

### Disclaimer

This project was developed in a controlled local environment using fictional accounts for educational purposes. No production applications or real user data were tested.
