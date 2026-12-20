import hashlib

filename = input("Enter file name:")
data = open(filename,"rb").read()
new_hash = hashlib.sha256(data).hexdigest()
print("SHA-256:",new_hash)

old_hash = input("paste an old hash to compare (or press enter to skip):")
if old_hash: print("MATCH: file unchanged" if old_hash.strip().lower() == new_hash else "DIFFERENT: file was changed")