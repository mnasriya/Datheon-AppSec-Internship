
# IDOR Vulnerability Assessment Report

## 1. Project Information

- Internship: Application Security & API Pentesting
- Organization: Datheon
- Task: Task 1 – Black-Box Reconnaissance & URL Parameter Fuzzing
- Project: IDOR Discovery and Remediation
- Testing Environment: Localhost

## 2. Objective

To understand and demonstrate Insecure Direct Object Reference (IDOR), also known as Broken Object Level Authorization (BOLA), in a web API.

## 3. Tools Used

- Python 3.11
- Flask
- Postman
- Visual Studio Code
- Windows

## 4. Test Environment

A local Flask API was created with two fictional user accounts.

| User | ID |
|---|---|
| Alice | 101 |
| Bob | 102 |

API endpoint:

GET /api/user/{user_id}

## 5. Vulnerability Description

The initial API implementation allowed users to retrieve records by changing the user ID in the URL.

The endpoint did not verify whether the requester was authorized to access the requested record.

This demonstrated an IDOR/BOLA vulnerability in the simulated application.

## 6. Remediation

The API was modified to include:

1. Authentication using demonstration bearer tokens.
2. User identity verification.
3. Object-level authorization checks.
4. Appropriate HTTP error responses.

## 7. Security Testing Results

| Test | Expected Response | Result |
|---|---|---|
| No authentication | 401 Unauthorized | Passed |
| Alice accesses Bob's record | 403 Forbidden | Passed |
| Alice accesses her own record | 200 OK | Passed |

## 8. Evidence

Screenshots are maintained in the screenshots folder.

- 401 Unauthorized
- 403 Forbidden
- 200 OK

## 9. CVSS Assessment

Illustrative CVSS 3.1 vector for the initial simulated vulnerability:

AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:N/A:N

Estimated severity: 5.3 – Medium.

This score is an assumption-based assessment for the local demonstration, not a finding against a production application.

## 10. Conclusion

The practical demonstrated how missing object-level authorization can expose user information through API endpoints.

Authentication and authorization checks were implemented to prevent unauthorized access.

Testing confirmed that unauthorized requests were rejected while legitimate requests were successful.

## 11. Learning Outcomes

- Understanding IDOR and BOLA.
- API testing using Postman.
- Working with HTTP GET requests.
- Implementing authentication and authorization.
- Identifying and fixing access control weaknesses.

## Disclaimer

This project was conducted entirely in a controlled local environment using fictional test accounts. No production systems or real user information were tested.
