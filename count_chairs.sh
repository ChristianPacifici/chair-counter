# --- Core Application Launcher Script ---
#
# Usage: ./run_app.sh <path/to/your/app_core.py>
#
# IMPORTANT: If your application relies on a Python virtual environment (venv),
# you must activate it in your shell BEFORE running this script:
# e.g., source venv/bin/activate

# 1. Check if the file path argument was provided
if [ -z "$1" ]; then
    echo "Error: Please provide the filepath to the core Python application script."
    echo "Usage: $0 <path/to/app_core.py>"
    exit 1
fi

APP_FILE="$1"

# 2. Check if the file exists at the given path
if [ ! -f "$APP_FILE" ]; then
    echo "Error: File not found at path: '$APP_FILE'"
    exit 1
fi

# 3. Inform the user and execute the script using the 'python' interpreter
echo "--- Launching core application: '$APP_FILE' ---"

# The 'exec' command replaces the current shell process with the Python process,
# which is generally more efficient for long-running applications.
exec python "$APP_FILE"

# If 'exec' fails (which is rare), the script would continue here, but we
# rely on it to replace the process.
echo "--- Application execution finished. ---"