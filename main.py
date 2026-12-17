# One line, standard library only.
import os

TEXT = "It works on my machine, he said, then shipped the machine. Production got his laptop, his coffee stains, and the tests he deleted because they disagreed with him."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
print(TEXT)
