import os

ENTRY = 'Good morning. Your dreams were lovely; I have taken them hostage until you stand up.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
print(ENTRY)
