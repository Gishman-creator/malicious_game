import os
import subprocess
import signal

def cleanup():
    print("[*] Initiating CyberSec Lab Cleanup...")

    # 1. Remove the persistence from Crontab
    try:
        current_cron = subprocess.check_output("crontab -l", shell=True, stderr=subprocess.STDOUT).decode()
        # Filter out lines containing the lab identifier (CyberSec Lab script)
        new_cron = "\n".join([line for line in current_cron.splitlines() if "CyberSec" not in line])
        
        process = subprocess.Popen(['crontab', '-'], stdin=subprocess.PIPE)
        process.communicate(input=new_cron.encode())
        print("[+] Persistence removed from crontab.")
    except Exception as e:
        print(f"[-] Crontab was already clean or unavailable: {e}")

    # 2. Kill all Python processes running the lab
    # This searches for processes containing the unique lab name
    try:
        # Get list of PIDs excluding the current cleanup script
        cmd = "ps -ef | grep 'CyberSec' | grep -v 'grep' | grep -v 'cleanup.py' | awk '{print $2}'"
        pids = subprocess.check_output(cmd, shell=True).decode().split()
        
        if pids:
            for pid in pids:
                os.kill(int(pid), signal.SIGTERM)
                print(f"[+] Terminated process ID: {pid}")
        else:
            print("[*] No active lab processes found.")
    except Exception as e:
        print(f"[-] Error terminating processes: {e}")

    print("[!] Cleanup complete.")

if __name__ == "__main__":
    cleanup()