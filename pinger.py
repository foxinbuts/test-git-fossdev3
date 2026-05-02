# Added change in pinger.py

import subprocess

def ping_host(host):
    """Ping a host and return True if reachable"""
    result = subprocess.run(['ping', '-c', '1', host], capture_output=True)
    return result.returncode == 0

def main():
    print("Pinger starting...")
    hosts = ['google.com', 'github.com', 'localhost']
    for host in hosts:
        status = "UP" if ping_host(host) else "DOWN"
        print(f"{host}: {status}")

if __name__ == "__main__":
    main()
