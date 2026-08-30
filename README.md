# Host Discovery Using Scapy

A simple Python-based **host discovery tool** built with the Scapy library. The script scans a specified IP range by sending ICMP packets and identifies hosts that respond.

## Features

* ICMP-based host discovery
* Scans a customizable IP range
* Detects active hosts
* Measures host response time
* Displays individual scan results
* Provides a final scan summary

## Requirements

* Python 3
* Scapy

Install Scapy with:

```bash
pip install scapy
```

On Linux, packet transmission may require elevated privileges:

```bash
sudo python3 scan.py
```

## How It Works

The script constructs an ICMP packet for each IP address in the specified range:

```python
packet = IP(dst=ip) / ICMP()
```

It then sends the packet and waits for a response using Scapy's `sr1()` function.

The basic workflow is:

```text
IP Range
   ↓
Generate IP Address
   ↓
Create IP + ICMP Packet
   ↓
Send Packet
   ↓
Wait for Response
   ↓
Response?
 ┌─┴─────────┐
Yes          No
 ↓            ↓
Active       No Response
Host
 ↓
Measure Response Time
 ↓
Scan Summary
```

## Usage

The example in the script scans:

```text
192.168.1.1 - 192.168.1.20
```

This is configured at the bottom of the script:

```python
scan_ip_range("192.168.1", 1, 20)
```

You can change the network and range according to your authorized lab environment.

For example:

```python
scan_ip_range("192.168.1", 1, 50)
```

This scans:

```text
192.168.1.1 - 192.168.1.50
```

## Example Output

```text
Scanning 192.168.1.1 to 192.168.1.20...

[+] Host 192.168.1.1 is active — Response time: 2.31 ms
[-] Host 192.168.1.2 did not respond
[+] Host 192.168.1.5 is active — Response time: 1.87 ms

--- Scan Summary ---
Total active hosts: 2
192.168.1.1 -> 2.31 ms
192.168.1.5 -> 1.87 ms
```

The script stores responding hosts together with their measured response times and prints them in the final summary.

## Main Components

### `IP()`

Creates the IP layer of the packet.

```python
IP(dst=ip)
```

The destination is set to the IP address currently being scanned.

### `ICMP()`

Creates an ICMP packet used for host discovery.

```python
ICMP()
```

### `sr1()`

Sends the packet and waits for the first response:

```python
reply = sr1(packet, timeout=1, verbose=0)
```

The script uses a **1-second timeout** for each IP address.

### Response Time

The script measures the time taken for a response:

```python
response_time = (end_time - start_time) * 1000
```

The result is displayed in milliseconds.

## Important Limitation

A host not responding to ICMP does **not necessarily mean the host is offline**. Firewalls or network configurations can block ICMP packets.

Therefore, this tool should be considered a basic ICMP host discovery technique rather than a definitive test of whether a device exists.

## Learning Objectives

This project helps demonstrate:

* Scapy fundamentals
* IP packet construction
* ICMP
* Network host discovery
* Sending packets with `sr1()`
* Network response handling
* Response-time measurement
* Python loops and functions

## Ethical Use

Use this scanner only against systems and networks that you own or have explicit permission to test.

For cybersecurity learning, a local virtual lab or authorized CTF environment is ideal.
