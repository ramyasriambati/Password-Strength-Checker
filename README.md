# Password Strength Checker

An educational Python desktop application reconstructed from the code screenshots on pages 22–24 of a cybersecurity internship team project report (Supraja Technologies). This is a revised reconstruction, not the original source file.

## Features
- Tkinter GUI with masked password entry
- Rule-based weak, moderate and strong ratings
- Illustrative exhaustive-search time estimate
- Optional Have I Been Pwned password lookup using the SHA-1 hash prefix range API; plaintext is not transmitted
- Random password examples generated using Python's secrets module

## Setup
Use Python 3.10 or later with Tkinter installed. From the repository directory:

```sh
python -m pip install -r requirements.txt
python password_strength_checker.py
```

## Limitations and verification
Use sample passwords only. The rating is a simple character-class heuristic, not a security guarantee. The time estimate assumes uniform exhaustive search at one million guesses per second and does not model dictionary attacks or actual password storage. A missing breach match does not establish safety. Online lookup is optional; network errors are reported as unavailable. The GUI and live API have not been verified in this environment. Basic logic was tested locally.

## Reconstruction changes
Replaced predictable password suggestions with random examples, added network timeout/error handling, made online lookup opt-in, and removed personal details and local file paths. The project information dialog replaces the original HTML information page.

## Attribution
Originally developed as a team internship project. Confirm permission to redistribute and acknowledge all original contributors before making this repository public. No license is asserted.
