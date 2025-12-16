# 🔒 Password Strength Assessor Tool

## 🌟 Overview

This program fulfills **Task 03** by building a tool designed to assess the **strength of a password**. It evaluates the password against key security criteria and provides a strength rating (e.g., Weak, Moderate, Strong) to the user.

This tool is vital for encouraging users to create passwords that are resistant to common hacking methods like brute-force attacks.

## 🔑 Assessment Criteria

The strength of the password is assessed based on the presence of the following criteria. Each criterion often contributes points to the overall strength score:

1.  **Length:** The total number of characters in the password (e.g., a minimum of 8 characters).
2.  **Uppercase Letters:** Presence of at least one uppercase letter (A-Z).
3.  **Lowercase Letters:** Presence of at least one lowercase letter (a-z).
4.  **Numbers:** Presence of at least one digit (0-9).
5.  **Special Characters:** Presence of at least one special symbol (e.g., !, @, #, $, %, etc.).

## 🛠️ Requirements

* **Python 3** (or the programming language used for the implementation). No external libraries are typically required.

## 🚀 How to Run

1.  **Save the Code:** Save the program code (e.g., `password_strength.py`).
2.  **Execute:** Run the program from your terminal:

    ```bash
    python password_strength.py
    ```

3.  **Follow Prompts:** The program will prompt you to enter the password you wish to assess.

## 💻 Example Scoring System

The program typically uses a point-based system to calculate the strength:

| Criterion | Requirement | Points Awarded |
| :--- | :--- | :--- |
| **Minimum Length** | $\ge 8$ characters | 2 points |
| **Uppercase** | $\ge 1$ character | 1 point |
| **Lowercase** | $\ge 1$ character | 1 point |
| **Numbers** | $\ge 1$ character | 1 point |
| **Special Chars** | $\ge 1$ character | 1 point |
| **Total Max Score** | | **6 points** |

### Strength Rating Table:

| Total Score | Rating | Recommendation |
| :--- | :--- | :--- |
| **0-2** | **Weak** | Needs significant improvement. |
| **3-4** | **Moderate** | Acceptable, but could be stronger. |
| **5-6** | **Strong** | Excellent complexity and security. |

## ⚙️ Core Logic

The tool iterates through the user's password and uses conditional logic (e.g., regular expressions or string methods) to check for the presence of each required character type, tallying the score based on the system defined above.

## 📝 Future Enhancements

* [ ] Calculate and display the **estimated time** required to crack the password.
* [ ] Check the password against a **list of common or leaked passwords** (pwned passwords).
* [ ] Provide **live feedback** to the user as they type the password.
* [ ] Enforce a minimum count for each character type (e.g., at least 2 numbers).
