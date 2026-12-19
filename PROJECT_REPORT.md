# MINI PROJECT REPORT
## CyberShield – Password Security Toolkit

**Course:** MCA Semester I – Mini Project (MPR541MRP)  
**Technology:** Python  
**Application type:** Desktop GUI  
**Student name:** ____________________  
**Roll number:** ____________________  
**College:** ____________________  
**Academic year:** ____________________

---

## 1. Introduction
CyberShield – Password Security Toolkit is a Python desktop application designed to demonstrate basic password-security practices. It checks common password characteristics, generates random passwords, and displays a SHA-256 hash for educational purposes.

## 2. Problem Statement
Users sometimes choose short or predictable passwords. Beginners also need a simple way to understand password characteristics and hashing. This project provides a small offline application to demonstrate these concepts.

## 3. Objectives
- To develop a working desktop application using Python.
- To evaluate basic password characteristics.
- To generate random passwords of a selected length.
- To demonstrate SHA-256 hashing.
- To provide a simple and understandable graphical interface.

## 4. Scope
The application is intended for learning and classroom demonstration. It works locally and does not save or transmit the entered text. It is not a complete enterprise password manager or a definitive password-auditing tool.

## 5. Software and Hardware Requirements
**Software:** Windows, Python 3.8+, Tkinter, code editor (optional).  
**Hardware:** Computer/laptop capable of running Python; keyboard, display and basic memory/storage.

## 6. Functional Requirements
1. The user can enter text in the password field.
2. The application can show or hide the entered text.
3. The application checks length, uppercase, lowercase, digits and special characters.
4. The application generates a random password between 8 and 64 characters.
5. The user can copy the generated password.
6. The application can display the SHA-256 digest of entered demo text.

## 7. Design and Working
**Input:** Text/password and requested generated-password length.  
**Processing:** Python functions evaluate character groups, generate random characters using the `secrets` module, and calculate a SHA-256 digest using `hashlib`.  
**Output:** Strength label, checklist, generated password, and hash value.

### Basic workflow
User opens application → enters demo text → checks strength or generates a password → views result.  
For hashing, the user enters demo text → selects SHA-256 → views digest.

## 8. Modules Used
- `tkinter`: graphical user interface.
- `string`: character groups such as letters, digits and punctuation.
- `secrets`: secure random selection for generated passwords.
- `hashlib`: SHA-256 hashing demonstration.

## 9. Implementation
The application is implemented in `main.py`. The `evaluate_password()` function checks password characteristics. The `generate_password()` function creates a random password. The `sha256_demo()` function returns a SHA-256 digest. The `CyberShieldApp` class builds the GUI and connects buttons to these functions.

## 10. Testing
Refer to `TEST_CASES.md` for sample test cases. Test the application with sample values and attach your own screenshots after running it.

## 11. Limitations
- Strength assessment is a basic educational heuristic.
- SHA-256 is not suitable by itself for storing user passwords.
- No user accounts, database, or password vault is included.
- The application does not check passwords against breached-password databases.

## 12. Future Scope
- Add a password policy configuration screen.
- Add a password-strength meter with more advanced estimation.
- Add secure password storage using Argon2id or bcrypt if a vault feature is developed.
- Add exportable security-awareness reports.

## 13. Conclusion
CyberShield demonstrates how Python can be used to create a simple cybersecurity-related desktop application. It combines password checks, password generation and a hashing demonstration in one interface.

## 14. References
- Python documentation: https://docs.python.org/3/
- Tkinter documentation: https://docs.python.org/3/library/tkinter.html
- Python `secrets` documentation: https://docs.python.org/3/library/secrets.html
- Python `hashlib` documentation: https://docs.python.org/3/library/hashlib.html
