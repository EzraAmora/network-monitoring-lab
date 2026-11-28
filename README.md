# Network Monitoring Lab

## Overview
This project demonstrates basic network configuration, connectivity testing,
troubleshooting, and automated network monitoring using two Ubuntu virtual
machines.

## Tools Used
- Oracle VirtualBox
- Ubuntu Linux
- Python
- NetworkManager (nmcli)
- Ping
- Traceroute

## Network Configuration
- Client VM: 192.168.10.2/24
- Server VM: 192.168.10.3/24
- Subnet: 192.168.10.0/24
- Adapter 1: NAT
- Adapter 2: Lab network

## Troubleshooting
Initially, the virtual machines could not commmunicate.
I investigated the network interfaces and discovered
that the second network adapter was disconnected. 

I configured the network connection using nmcli 
and verified connectivity using ping.

## Network Monitoring
I created a Python script that checks the reachability of
the server and records timestamped results in a log file.

## Results
- Established communication between both VMs.
- Verified connectivity with 0% packet loss.
- Analyzed network routes using traceroute.
- Tested network connectivity and recovery.
- Generated automated monitoring logs.

## Skills Developed
- Linux command-line fundamentals
- IP addressing and subnetting
- Network troubleshooting
- Virtual networking
- Python automation
- Logging and monitoring

