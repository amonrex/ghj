
filename = input("Enter the file name (e.g., assignment.txt): ")

try:
    with open(filename, "r") as f:
        content = f.read()

    modified_content = content.upper()

    new_filename = "modified_" + filename
    with open(new_filename, "w") as f:
        f.write(modified_content)

    print(f"✅ File has been read and modified version saved as {new_filename}")

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the filename and try again.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
