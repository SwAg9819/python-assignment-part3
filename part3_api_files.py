# =========================================
# Assignment — Part-3
# =========================================

import requests
from datetime import datetime

#Force create log file at start
open("error_log.txt", "a").close()

# --------------------------------
# Logger Function
# --------------------------------
def log_error(context, error_type, message):
    with open("error_log.txt", "a", encoding="utf-8") as f:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{time}] ERROR in {context}: {error_type} — {message}\n")


# --------------------------------
# Task 1 — File Write & Read
# --------------------------------
print("\n--- Task 1 ---\n")

with open("python_notes.txt", "w", encoding="utf-8") as f:
    f.write("Topic 1: Variables store data. Python is dynamically typed.\n")
    f.write("Topic 2: Lists are ordered and mutable.\n")
    f.write("Topic 3: Dictionaries store key-value pairs.\n")
    f.write("Topic 4: Loops automate repetitive tasks.\n")
    f.write("Topic 5: Exception handling prevents crashes.\n")

print("File written successfully.")

with open("python_notes.txt", "a", encoding="utf-8") as f:
    f.write("Topic 6: Functions improve code reuse.\n")
    f.write("Topic 7: APIs allow communication between systems.\n")

print("Lines appended.")

with open("python_notes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

for i, line in enumerate(lines, start=1):
    print(f"{i}. {line.strip()}")

print("Total lines:", len(lines))

keyword = input("\nEnter keyword to search: ").lower()

found = False
for line in lines:
    if keyword in line.lower():
        print(line.strip())
        found = True

if not found:
    print("No match found.")


# --------------------------------
# Task 2 — API Integration
# --------------------------------
print("\n--- Task 2 ---\n")

try:
    res = requests.get("https://dummyjson.com/products?limit=20", timeout=5)
    data = res.json()

    print("ID | Title | Price")
    for p in data["products"]:
        print(p["id"], "|", p["title"], "|", p["price"])

except Exception as e:
    print("API error:", e)
    log_error("fetch_products", "Exception", str(e))


# --------------------------------
# Task 3 — Exception Handling
# --------------------------------
print("\n--- Task 3 ---\n")

def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))


def read_file_safe(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")

print(read_file_safe("python_notes.txt"))
read_file_safe("ghost_file.txt")


# --------------------------------
# Input Validation Loop (FIXED)
# --------------------------------
while True:
    user_input = input("\nEnter product ID (or 'quit'): ")

    if user_input.lower() == "quit":
        break

    if not user_input.isdigit():
        print("Invalid input!")
        continue

    pid = int(user_input)

    try:
        res = requests.get(f"https://dummyjson.com/products/{pid}", timeout=5)

        if res.status_code == 404:
            print("Product not found.")
            log_error("lookup_product", "HTTPError", f"404 for ID {pid}")
        else:
            product = res.json()
            print(product["title"], "-", product["price"])

    except Exception as e:
        print("Error:", e)
        log_error("lookup_product", "Exception", str(e))


# --------------------------------
# Task 4 — Logging Demo
# --------------------------------
print("\n--- Task 4 ---\n")

# Force a connection error
try:
    requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=3)
except Exception as e:
    log_error("test_connection", "ConnectionError", str(e))

# Force HTTP error
res = requests.get("https://dummyjson.com/products/999")
if res.status_code != 200:
    log_error("lookup_product", "HTTPError", "404 Not Found for product ID 999")

# Print log file
print("\nError Log Content:\n")
with open("error_log.txt", "r", encoding="utf-8") as f:
    print(f.read())