import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

LOG_FILE = 'system_logs.csv'

def show_graphs():
    """Reads system_logs.csv and displays CPU, Memory, Disk, and Network usage graphs."""
    try:
        # Read the data using pandas
        df = pd.read_csv(LOG_FILE)
        
        if df.empty:
            print("Log file is empty. Please monitor the system first.")
            return

        # 1. Format the timestamps
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        time_labels = df['Timestamp'].dt.strftime('%H:%M:%S')

        # 2. Calculate network speed in KB/s using pandas diff()
        # Since monitoring happens at 1-second intervals, diff gives bytes per second.
        # We divide by 1024 to convert bytes to Kilobytes.
        df['Upload_Speed_KB'] = df['Network_Sent_Bytes'].diff() / 1024
        df['Download_Speed_KB'] = df['Network_Recv_Bytes'].diff() / 1024

        # Fill the very first entry (which will be NaN because there is no previous row) with 0
        df['Upload_Speed_KB'] = df['Upload_Speed_KB'].fillna(0)
        df['Download_Speed_KB'] = df['Download_Speed_KB'].fillna(0)

        # Clip negative speeds to 0 in case network counters reset
        df['Upload_Speed_KB'] = df['Upload_Speed_KB'].clip(lower=0)
        df['Download_Speed_KB'] = df['Download_Speed_KB'].clip(lower=0)

        # Use seaborn for professional styling
        sns.set_theme(style="darkgrid")
        
        # Create a beautiful 2x2 grid of subplots
        fig, axs = plt.subplots(2, 2, figsize=(14, 10))
        (ax1, ax2), (ax3, ax4) = axs
        
        x = np.arange(len(df))

        # Plot 1: CPU Usage
        ax1.plot(x, df['CPU_Usage_Percent'], color='royalblue', label='CPU (%)', linewidth=2)
        ax1.set_title('CPU Usage Over Time', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Usage (%)')
        ax1.set_ylim(0, 100)
        ax1.legend()

        # Plot 2: Memory Usage
        ax2.plot(x, df['Memory_Usage_Percent'], color='forestgreen', label='Memory (%)', linewidth=2)
        ax2.set_title('Memory Usage Over Time', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Usage (%)')
        ax2.set_ylim(0, 100)
        ax2.legend()

        # Plot 3: Disk Usage
        ax3.plot(x, df['Disk_Usage_Percent'], color='darkorange', label='Disk (%)', linewidth=2)
        ax3.set_title('Disk Usage Over Time', fontsize=12, fontweight='bold')
        ax3.set_ylabel('Usage (%)')
        ax3.set_ylim(0, 100)
        ax3.legend()

        # Plot 4: Network Speeds (Upload & Download)
        ax4.plot(x, df['Upload_Speed_KB'], color='crimson', label='Upload (KB/s)', linewidth=1.5)
        ax4.plot(x, df['Download_Speed_KB'], color='teal', label='Download (KB/s)', linewidth=1.5)
        ax4.set_title('Network Speeds Over Time', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Speed (KB/s)')
        ax4.legend()

        # 3. Apply clean timestamp ticks on the x-axis to prevent overlapping text
        num_points = len(df)
        ticks_count = min(6, num_points)
        tick_indices = np.linspace(0, num_points - 1, ticks_count, dtype=int)
        
        for ax in [ax1, ax2, ax3, ax4]:
            ax.set_xticks(tick_indices)
            ax.set_xticklabels([time_labels.iloc[i] for i in tick_indices], rotation=15)
            # Add "Time" label on bottom plots
            if ax in [ax3, ax4]:
                ax.set_xlabel('Time')
        
        plt.tight_layout()
        plt.show()

    except FileNotFoundError:
        print(f"Error: Could not find {LOG_FILE}. Please start monitoring first to create it.")
    except pd.errors.EmptyDataError:
        print(f"Error: {LOG_FILE} is empty.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
