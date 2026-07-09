# Print hello world and memory usage every 10 seconds 
# 09/07/2026

# Imports packages

import psutil
import time
from datetime import datetime as dt

# Function to get memory usage of the current process in MB

def Pro_memory_usage():
    
    # Get the current process
    process = psutil.Process()
    
    # Get memory usage in bytes
    memory_usage = process.memory_info().rss
    
    # Convert to megabytes
    memory_usage_mb = memory_usage / (1024 * 1024)
    
    return memory_usage_mb

# Memory prints to 10 decimal places to show memory usage accurately and prints the time in HH:MM:SS format every 10 seconds
# function to print hello world and memory usage every 10 seconds

def main():
    while True:
        print("Hello, World!")
        memory_usage = Pro_memory_usage()
        print(f"Time: {dt.now().strftime('%H:%M:%S')}: Memory Usage: {memory_usage:.10f} MB")
        time.sleep(10)


# Start the program
print("Starting the program...")
main()





