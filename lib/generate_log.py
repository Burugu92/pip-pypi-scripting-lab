from datetime import datetime
import os

    # TODO: Implement log generation logic

    # STEP 1: Validate input
    # Hint: Check if data is a list

    # STEP 2: Generate a filename with today's date (e.g., "log_20250408.txt")
    # Hint: Use datetime.now().strftime("%Y%m%d")

    # STEP 3: Write the log entries to a file using File I/O
    # Use a with open() block and write each line from the data list
    # Example: file.write(f"{entry}\n")

    # STEP 4: Print a confirmation message with the filename
# lib/generate_log.py

def generate_log(log_entries):
    """
    Generate a timestamped log file from a list of strings.
    Returns the filename created.
    Raises ValueError if input is not a list.
    """
    # Raise error if input is not a list
    if not isinstance(log_entries, list):
        raise ValueError("Input must be a list")

    # Create filename using current date
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # Write each entry to the file
    with open(filename, "w") as file:
        for entry in log_entries:
            file.write(f"{entry}\n")

    # Return filename so tests can check it
    return filename


# Example usage (optional)
if __name__ == "__main__":
    sample_entries = ["User logged in", "Report exported"]
    generated_file = generate_log(sample_entries)
    print(f"Log written to {generated_file}")
