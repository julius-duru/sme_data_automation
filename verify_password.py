from argon2 import PasswordHasher

ph = PasswordHasher()

stored_hash = "$argon2id$v=19$m=65536,t=3,p=4$vELGC0u2K+MqRnqVIPxt/Q$ko76Zr5SzrivxCnSDMJq4kD7OuWo8ZIsr1YxlW3bKYs"

try:
    ph.verify(stored_hash, "admin123")
    print("Password is correct")
except:
    print("Invalid password")