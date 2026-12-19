"""
CyberShield - Password Security Toolkit
MCA Semester I Mini Project
A beginner-friendly desktop application built with Python and Tkinter.

Privacy note: Passwords are processed locally and are not saved or transmitted.
SHA-256 is demonstrated for learning only; it is not a recommended password-storage
algorithm. Real systems should use Argon2id, scrypt, or bcrypt with unique salts.
"""

import hashlib
import secrets
import string
import tkinter as tk
from tkinter import messagebox


APP_TITLE = "CyberShield - Password Security Toolkit"


def evaluate_password(password):
    """Return a strength label, score, and improvement suggestions."""
    checks = {
        "At least 8 characters": len(password) >= 8,
        "At least 12 characters (recommended)": len(password) >= 12,
        "Contains uppercase letter": any(c.isupper() for c in password),
        "Contains lowercase letter": any(c.islower() for c in password),
        "Contains a number": any(c.isdigit() for c in password),
        "Contains a special character": any(c in string.punctuation for c in password),
    }

    score = sum(checks.values())
    if not password:
        strength = "Not checked"
    elif len(password) < 8 or score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    suggestions = [name for name, passed in checks.items() if not passed]
    return strength, score, checks, suggestions


def generate_password(length=16):
    """Generate a password containing all four character groups."""
    if length < 8:
        raise ValueError("Password length must be at least 8.")
    groups = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice("!@#$%^&*()-_=+[]{}?"),
    ]
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+[]{}?"
    groups.extend(secrets.choice(alphabet) for _ in range(length - len(groups)))
    # secrets.SystemRandom uses a cryptographically strong source for shuffling.
    secrets.SystemRandom().shuffle(groups)
    return "".join(groups)


def sha256_demo(password):
    """Return a SHA-256 digest for an educational demonstration."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


class CyberShieldApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("760x650")
        self.root.minsize(650, 570)
        self.root.configure(bg="#101827")

        self.password_var = tk.StringVar()
        self.length_var = tk.StringVar(value="16")
        self.show_password_var = tk.BooleanVar(value=False)

        self.build_ui()

    def build_ui(self):
        header = tk.Frame(self.root, bg="#101827")
        header.pack(fill="x", padx=24, pady=(20, 8))

        tk.Label(
            header, text="CYBERSHIELD", font=("Segoe UI", 23, "bold"),
            fg="#5eead4", bg="#101827"
        ).pack(anchor="w")
        tk.Label(
            header, text="PASSWORD SECURITY TOOLKIT",
            font=("Segoe UI", 10, "bold"), fg="#cbd5e1", bg="#101827"
        ).pack(anchor="w", pady=(2, 0))

        card = tk.Frame(self.root, bg="#1e293b", padx=20, pady=18)
        card.pack(fill="both", expand=True, padx=24, pady=12)

        tk.Label(card, text="1. Check password strength",
                 font=("Segoe UI", 14, "bold"), fg="white",
                 bg="#1e293b").pack(anchor="w")

        entry_row = tk.Frame(card, bg="#1e293b")
        entry_row.pack(fill="x", pady=(10, 5))
        self.password_entry = tk.Entry(
            entry_row, textvariable=self.password_var, show="*",
            font=("Segoe UI", 12), bg="#f8fafc", fg="#0f172a",
            relief="flat", insertbackground="#0f172a"
        )
        self.password_entry.pack(side="left", fill="x", expand=True, ipady=9)
        tk.Checkbutton(
            entry_row, text="Show", variable=self.show_password_var,
            command=self.toggle_password, bg="#1e293b", fg="white",
            selectcolor="#334155", activebackground="#1e293b",
            activeforeground="white"
        ).pack(side="left", padx=(10, 0))

        tk.Button(
            card, text="Check Strength", command=self.check_strength,
            bg="#0f766e", fg="white", activebackground="#115e59",
            activeforeground="white", relief="flat",
            font=("Segoe UI", 10, "bold"), padx=15, pady=8
        ).pack(anchor="w", pady=5)

        self.strength_label = tk.Label(
            card, text="Strength: Not checked", font=("Segoe UI", 12, "bold"),
            fg="#e2e8f0", bg="#1e293b"
        )
        self.strength_label.pack(anchor="w", pady=(5, 2))

        self.checks_label = tk.Label(
            card, text="Enter a password and select Check Strength.",
            justify="left", anchor="w", font=("Segoe UI", 9),
            fg="#cbd5e1", bg="#1e293b"
        )
        self.checks_label.pack(fill="x", pady=(0, 12))

        tk.Frame(card, bg="#475569", height=1).pack(fill="x", pady=8)

        tk.Label(card, text="2. Generate a strong password",
                 font=("Segoe UI", 14, "bold"), fg="white",
                 bg="#1e293b").pack(anchor="w", pady=(5, 8))

        gen_row = tk.Frame(card, bg="#1e293b")
        gen_row.pack(fill="x")
        tk.Label(gen_row, text="Length (8-64):", fg="#e2e8f0",
                 bg="#1e293b", font=("Segoe UI", 10)).pack(side="left")
        tk.Entry(gen_row, textvariable=self.length_var, width=6,
                 font=("Segoe UI", 11)).pack(side="left", padx=8)
        tk.Button(
            gen_row, text="Generate", command=self.make_password,
            bg="#2563eb", fg="white", activebackground="#1d4ed8",
            activeforeground="white", relief="flat",
            font=("Segoe UI", 10, "bold"), padx=14, pady=7
        ).pack(side="left")

        self.generated_var = tk.StringVar()
        tk.Entry(
            card, textvariable=self.generated_var, state="readonly",
            readonlybackground="#f8fafc", fg="#0f172a",
            font=("Consolas", 11)
        ).pack(fill="x", pady=10, ipady=7)

        tk.Button(
            card, text="Copy generated password", command=self.copy_password,
            bg="#475569", fg="white", activebackground="#334155",
            activeforeground="white", relief="flat", padx=12, pady=6
        ).pack(anchor="w")

        tk.Frame(card, bg="#475569", height=1).pack(fill="x", pady=14)

        tk.Label(card, text="3. SHA-256 hashing demonstration",
                 font=("Segoe UI", 14, "bold"), fg="white",
                 bg="#1e293b").pack(anchor="w")
        tk.Label(
            card, text="Creates a SHA-256 digest of the entered text for learning.",
            font=("Segoe UI", 9), fg="#cbd5e1", bg="#1e293b"
        ).pack(anchor="w", pady=(3, 6))
        tk.Button(
            card, text="Generate SHA-256 Hash", command=self.make_hash,
            bg="#7c3aed", fg="white", activebackground="#6d28d9",
            activeforeground="white", relief="flat", padx=12, pady=7
        ).pack(anchor="w")
        self.hash_output = tk.Text(
            card, height=2, wrap="word", font=("Consolas", 9),
            bg="#0f172a", fg="#a7f3d0", relief="flat"
        )
        self.hash_output.pack(fill="x", pady=(7, 0))
        self.hash_output.configure(state="disabled")

        footer = tk.Label(
            self.root,
            text="Privacy: Your input stays on this computer. Do not enter a real password for classroom demos.",
            font=("Segoe UI", 8), fg="#94a3b8", bg="#101827"
        )
        footer.pack(pady=(0, 14))

    def toggle_password(self):
        self.password_entry.configure(show="" if self.show_password_var.get() else "*")

    def check_strength(self):
        password = self.password_var.get()
        strength, score, checks, suggestions = evaluate_password(password)
        color = {"Weak": "#fca5a5", "Medium": "#fcd34d",
                 "Strong": "#5eead4", "Not checked": "#e2e8f0"}[strength]
        self.strength_label.configure(text=f"Strength: {strength}  ({score}/6 checks)", fg=color)
        lines = [("✓ " if passed else "✗ ") + name for name, passed in checks.items()]
        if suggestions:
            lines.append("\\nSuggestions: " + "; ".join(suggestions))
        self.checks_label.configure(text="\\n".join(lines))

    def make_password(self):
        try:
            length = int(self.length_var.get())
            self.generated_var.set(generate_password(length))
        except ValueError as exc:
            messagebox.showerror("Invalid length", str(exc) if str(exc) else "Enter a number from 8 to 64.")
        except Exception:
            messagebox.showerror("Invalid length", "Enter a whole number from 8 to 64.")
        else:
            if length > 64:
                self.generated_var.set("")
                messagebox.showerror("Invalid length", "Choose a length from 8 to 64.")

    def copy_password(self):
        value = self.generated_var.get()
        if not value:
            messagebox.showinfo("Nothing to copy", "Generate a password first.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(value)
        messagebox.showinfo("Copied", "Generated password copied to clipboard.")

    def make_hash(self):
        password = self.password_var.get()

        if not password:
            messagebox.showwarning(
                "Input required",
                "Enter demo text first."
            )
            return

        digest = hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()

        self.hash_output.configure(state="normal")
        self.hash_output.delete("1.0", "end")
        self.hash_output.insert("1.0", digest)
        self.hash_output.configure(state="disabled")

        messagebox.showinfo(
            "SHA-256 Hash Generated",
            digest
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = CyberShieldApp(root)
    root.mainloop()
