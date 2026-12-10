# Time capsule (Cyber Security Base project 1)

Time Capsule is a Django web application that allows users to create and store personal messages that can be opened on a specific date set by the user. The application contains five intentional flaws from OWASP top 10 2021 list for educational purposes.

## Installation

1. Clone the repository
2. Create and activate a virtual environment

   ```bash
   python -m venv venv
   venv\Scripts\activate        (Windows)
   source venv/bin/activate     (macOS/Linux)
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create the database:

   ```bash
   python manage.py migrate
   ```

5. Start the server:

   ```bash
   python manage.py runserver
   ```

6. Open <http://127.0.0.1:8000/> and register a user

## Flaws

- Flaw 1 - A01:2021 Broken Access Control: Users can access capsules belonging to other users and open capsules before their unlock date.
- Flaw 2 - A03:2021 Injection: User input is directly inserted into an SQL query when searching for capsules.
- Flaw 3 - A02:2021 Cryptographic Failures: Capsule messages are stored in plaintext in the database.
- Flaw 4 - A07:2021 Identification and Authentication Failures: Password validation is disabled, allowing users to register with weak passwords.
- Flaw 5 - A09:2021 Security Logging and Monitoring Failures: Failed login attempts are not explicitly recorded in security logs
  
## Testing the fix for Flaw 3

The encryption fix requires a Fernet key to be set as the CAPSULE_KEY environment variable before starting the server.
Generate a key:
  python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
Set the generated key on Windows Command Prompt:
  set "CAPSULE_KEY=YOUR_KEY"
Or on macOS/Linux:
  export CAPSULE_KEY=YOUR_KEY
Use the same key when encrypting and decrypting messages. Test the fix with newly created capsules, as existing plaintext messages are not automatically encrypted.

## Screenshots

The screenshots/ folder has 16 screenshots showing the five security flaws before and after applying the corresponding fixes

## Disclaimer

This application is intentionally vulnerable. It was developed for educational purposes as part of Cyber Security Base course. It should be only used in a local testing environment and it shouldn't be deployed in production.
