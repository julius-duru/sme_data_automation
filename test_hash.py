from argon2 import PasswordHasher

ph = PasswordHasher()

admin_hash = ph.hash("admin123")
analyst_hash = ph.hash("analyst123")

print("Admin Password Hash:")
print(admin_hash)

print("\nAnalyst Password Hash:")
print(analyst_hash)