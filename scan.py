#!/bin/python3

from scapy.all import ICMP, IP, sr1
import time


def scan_ip_range(base_ip, start, end):
    print(f"Scanning {base_ip}.{start} to {base_ip}.{end}...\n")
    active_hosts = []

    for i in range(start, end + 1):
        ip = f"{base_ip}.{i}"
        packet = IP(dst=ip) / ICMP()

        start_time = time.time()
        reply = sr1(packet, timeout=1, verbose=0)
        end_time = time.time()

        if reply:
            response_time = (end_time - start_time) * 1000  # ms
            print(f"[+] Host {ip} is active — Response time: {response_time:.2f} ms")
            active_hosts.append((ip, response_time))
        else:
            print(f"[-] Host {ip} did not respond")

    print("\n--- Scan Summary ---")
    print(f"Total active hosts: {len(active_hosts)}")
    for ip, rt in active_hosts:
        print(f"{ip} -> {rt:.2f} ms")

if __name__ == "__main__":
    # Example: scans 192.168.1.1 to 192.168.1.20
    scan_ip_range("192.168.1", 1, 20)
