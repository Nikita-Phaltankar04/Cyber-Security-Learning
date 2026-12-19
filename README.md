# CyberShield – Password Security Toolkit
MCA Semester I Mini Project (Python)

## What is this project?
CyberShield is a small desktop application that demonstrates basic password-security concepts. It checks password characteristics, generates random passwords, and demonstrates SHA-256 hashing.

## Features
1. Password strength checker
2. Password generator (8–64 characters)
3. SHA-256 hash demonstration
4. Simple Tkinter graphical user interface
5. Local processing; no network connection or database

## Requirements
- Python 3.8 or later
- Tkinter (included with most standard Windows Python installations)
- No third-party packages are required

## How to run on Windows
1. Extract the ZIP file.
2. Open the extracted `CyberShield_Password_Toolkit` folder.
3. Open Command Prompt in this folder.
4. Run: `python main.py`
5. The CyberShield application window will open.

If `python` is not recognized, install Python from https://www.python.org/downloads/ and select **Add Python to PATH** during installation.

## How to demonstrate
1. Type a sample password such as `Hello@12345` and click **Check Strength**.
2. Observe the strength label and the checklist.
3. Set the generator length (for example, 16) and click **Generate**.
4. Click **Copy generated password** to demonstrate clipboard support.
5. Enter sample text and click **Generate SHA-256 Hash**.

Use sample/demo text during classroom demonstration. Do not type or share your actual personal password.

## Important technical note
The SHA-256 option is an educational hashing demonstration, not a secure password-storage implementation. Real password storage should use a password-hashing algorithm such as Argon2id, scrypt, or bcrypt with a unique salt. The strength rating is a simple classroom heuristic and is not a guarantee that a password is safe.

## Project files
- `main.py` – application source code
- `PROJECT_REPORT.md` – editable project report draft
- `USER_MANUAL.md` – user instructions
- `TEST_CASES.md` – sample testing checklist
