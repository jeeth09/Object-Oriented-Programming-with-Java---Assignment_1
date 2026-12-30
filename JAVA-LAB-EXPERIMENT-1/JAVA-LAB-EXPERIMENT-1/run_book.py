import subprocess
result = subprocess.run(["java", "Book.java"], capture_output=True, text=True)
print(result.stdout, result.stderr, sep="", end="")
