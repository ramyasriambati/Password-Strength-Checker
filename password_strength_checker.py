"""Educational reconstruction of the internship prototype."""
import hashlib
import re
import secrets
import string
import tkinter as tk
from tkinter import messagebox
import requests


def strength(password):
    if len(password) < 8:
        return 'Weak'
    return 'Strong' if all(re.search(p, password) for p in (r'[a-z]', r'[A-Z]', r'[0-9]', r'[^\w\s]|_')) else 'Moderate'


def estimate_crack_time(password):
    size = sum(n for chars, n in ((string.ascii_lowercase, 26), (string.ascii_uppercase, 26), (string.digits, 10), (string.punctuation, 32)) if any(c in chars for c in password))
    if not size or not password:
        return 'Unavailable'
    # Illustrative exhaustive search at one million guesses per second.
    seconds = size ** min(len(password), 128) / 1_000_000
    for unit, divisor in [('years', 31536000), ('days', 86400), ('hours', 3600), ('minutes', 60)]:
        if seconds >= divisor:
            return f'{seconds/divisor:.2g} {unit}'
    return f'{seconds:.2g} seconds'


def check_breach(password):
    digest = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    try:
        response = requests.get('https://api.pwnedpasswords.com/range/' + digest[:5], headers={'Add-Padding': 'true'}, timeout=5)
        response.raise_for_status()
        for line in response.text.splitlines():
            suffix, count = line.split(':', 1)
            if suffix == digest[5:]:
                return int(count)
        return 0
    except (requests.RequestException, ValueError):
        return None


def suggest_password():
    groups = [string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation]
    chars = [secrets.choice(g) for g in groups]
    chars += [secrets.choice(''.join(groups)) for _ in range(16)]
    secrets.SystemRandom().shuffle(chars)
    return ''.join(chars)


def main():
    root = tk.Tk()
    root.title('Password Strength Checker')
    root.geometry('460x320')
    root.configure(bg='black')
    tk.Label(root, text='Password Strength Checker', font=('Arial', 16), bg='black', fg='white').pack(pady=15)
    tk.Label(root, text='Enter a sample password:', bg='black', fg='white').pack()
    entry = tk.Entry(root, show='*', width=35)
    entry.pack(pady=8)
    online = tk.BooleanVar(value=False)
    tk.Checkbutton(root, text='Check breach database online', variable=online, bg='black', fg='white', selectcolor='black').pack()
    def check():
        password = entry.get()
        if not password:
            messagebox.showwarning('Input error', 'Please enter a sample password.')
            return
        if len(password) > 128:
            messagebox.showwarning('Input error', 'Use at most 128 characters for this demo.')
            return
        count = check_breach(password) if online.get() else None
        status = ('Not requested' if not online.get() else 'Unavailable' if count is None else f'Found {count} times' if count else 'Not found in returned data')
        messagebox.showinfo('Password assessment', f'Strength: {strength(password)}\nIllustrative exhaustive search: {estimate_crack_time(password)}\nBreach check: {status}\nUse long, unique, randomly generated passwords. A strong rating is not a security guarantee.')
    tk.Button(root, text='Check Strength', command=check, bg='red', fg='white').pack(pady=10)
    tk.Button(root, text='Generate sample password', command=lambda: messagebox.showinfo('Random example', suggest_password())).pack()
    tk.Button(root, text='Project Info', command=lambda: messagebox.showinfo('Project Info', 'Educational reconstruction of a cybersecurity internship team project.')).pack(pady=8)
    root.mainloop()


if __name__ == '__main__':
    main()
