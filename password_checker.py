password = input("Enter a password: ")
score = 0

if len(password) >= 12:score += 1
if any(c.islower() for c in password):score += 1
if any(c.isupper() for c in password):score += 1
if any(c.isdigit() for c in password):score += 1
if any(not c.isalnum() for c in password):score += 1
if score <= 2:print("Weak") 
elif score <= 4:print("Medium") 
else:print("Strong")