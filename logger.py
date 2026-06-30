import csv
import os

LOG_FILE = 'system_logs.csv'

def save_data(timestamp, cpu, memory, disk, net_sent, net_recv):
    """Saves system data to a CSV file using Python's lightweight built-in csv module."""
    # Define the headers
    headers = [
        'Timestamp', 
        'CPU_Usage_Percent', 
        'Memory_Usage_Percent', 
        'Disk_Usage_Percent', 
        'Network_Sent_Bytes', 
        'Network_Recv_Bytes'
    ]
    
    # Check if the file exists to determine if we need to write the header row
    file_exists = os.path.exists(LOG_FILE)
    
    # Open the file in append mode ('a') with newline='' to prevent blank lines on Windows
    with open(LOG_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # If the file is new, write the header row first
        if not file_exists:
            writer.writerow(headers)
            
        # Write our system data row
        writer.writerow([timestamp, cpu, memory, disk, net_sent, net_recv])

def clear_logs():
    """Safely deletes the log CSV file if it exists."""
    if os.path.exists(LOG_FILE):
        try:
            os.remove(LOG_FILE)
            print(f"Log file '{LOG_FILE}' has been cleared successfully.")
        except Exception as e:
            print(f"Error clearing logs: {e}")
    else:
        print("No log file found to clear.")
