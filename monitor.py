import psutil
import time
import os
from datetime import datetime
from logger import save_data

def start_monitoring():
    """Continuously monitors system resources and saves to CSV until Ctrl+C is pressed."""
    print("\n--- Monitoring Started (Press Ctrl+C to stop) ---")
    
    # 1. Determine correct disk partition path based on OS
    # Windows paths use 'C:\' while Unix-based systems (Linux/macOS) use '/'
    disk_path = 'C:\\' if os.name == 'nt' else '/'
    
    try:
        # Call cpu_percent once to initialize it without blocking, 
        # so subsequent calls return actual percentage since last call
        psutil.cpu_percent(interval=None)
        
        # 2. Get initial network metrics and time for speed calculation
        # psutil.net_io_counters() returns cumulative bytes sent/received since boot.
        prev_net = psutil.net_io_counters()
        prev_time = time.time()
        
        while True:
            # 3. Get current metrics
            cpu = psutil.cpu_percent(interval=None) # Non-blocking call (returns % since last check)
            memory = psutil.virtual_memory().percent # Get system RAM usage in percentage
            disk = psutil.disk_usage(disk_path).percent  # Get system drive usage in percentage
            net = psutil.net_io_counters() # Fetch latest cumulative network bytes
            curr_time = time.time() # Capture precise current timestamp in epoch seconds
            
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S') # Format human-readable date/time
            
            # 4. Calculate network speed in KB/s
            # Subtract previous bytes from current bytes to get bytes transferred during this interval
            elapsed_time = curr_time - prev_time
            if elapsed_time <= 0:
                elapsed_time = 1  # Guard against division by zero errors
                
            bytes_sent_diff = net.bytes_sent - prev_net.bytes_sent
            bytes_recv_diff = net.bytes_recv - prev_net.bytes_recv
            
            # Divide by elapsed time to get Bytes/sec, then divide by 1024 to convert to Kilobytes/sec (KB/s)
            sent_speed_kb = (bytes_sent_diff / elapsed_time) / 1024
            recv_speed_kb = (bytes_recv_diff / elapsed_time) / 1024
            
            # 5. Print live data to terminal with formatted network speeds (rounded to 2 decimal places)
            print(f"[{timestamp}] CPU: {cpu}% | Memory: {memory}% | Disk: {disk}% | "
                  f"Upload: {sent_speed_kb:.2f} KB/s | Download: {recv_speed_kb:.2f} KB/s")
            
            # 6. Save raw cumulative data to CSV (keeps logger.py happy!)
            save_data(timestamp, cpu, memory, disk, net.bytes_sent, net.bytes_recv)
            
            # 7. Update tracking variables for next loop iteration
            prev_net = net
            prev_time = curr_time
            
            # Wait 1 second before next update
            time.sleep(1)
            
    except KeyboardInterrupt:
        # Handles user stopping the monitor via Ctrl+C, returning gracefully to the main menu
        print("\n--- Monitoring Stopped ---")
