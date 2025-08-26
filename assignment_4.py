# 1. File Read & Write Challenge 🖋️

try:
    # Open the input file in read mode
    with open("input.txt", "r", encoding="utf-8") as infile:
        content = infile.read()

    # Modify the content (convert to uppercase for example)
    modified_content = content.upper()

    # Write the modified content into a new file
    with open("output.txt", "w", encoding="utf-8") as outfile:
        outfile.write(modified_content)

    print("✅ File has been read, modified, and written to 'output.txt'.")

except FileNotFoundError:
    print("❌ Error: 'input.txt' does not exist.")



# 2. Error Handling Lab 🧪

filename = input("Enter the filename: ")

try:
    with open(filename, "r", encoding="utf-8") as file:
        print("\n📂 File contents:\n")
        print(file.read())

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' was not found.")
except PermissionError:
    print(f"❌ Error: You do not have permission to read '{filename}'.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
