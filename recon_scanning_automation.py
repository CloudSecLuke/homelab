'''
This script is intended to automate initial recon and scanning of a host.

Modify the arguments to customize the script to suit your needs. 
Information on nmap and arguments can be found at https://nmap.org/book/man.html

Author: Luke Miller
'''

import nmap
import pandas as pd
import io
import matplotlib.pyplot as plt

nm = nmap.PortScanner()

target = input("Enter the IP address to scan: ").strip()

try:
    nm.scan(target, arguments='-sV -A')

    for host in nm.all_hosts():
        print(f"Host: {host} ({nm[host].hostname()})")
        print(f"State: {nm[host].state()}")
        for proto in nm[host].all_protocols():
            ports = nm[host][proto].keys()
            for p in sorted(ports):
                svc = nm[host][proto][p]
                print(f"{proto.upper()} {p}\t{svc['state']}\t{svc.get('name','')}\t{svc.get('product','')} {svc.get('version','')}")
        
        # get the CSV string
        csv_data = nm.csv()
        #print("\nCSV summary:\n", csv_data)

        # load CSV into pandas directly from string
        analytics = pd.read_csv(io.StringIO(csv_data))
        print("\nAnalytics preview:\n", analytics.head())
        #print(plt.show())

except nmap.nmap.PortScannerError as e:
    print("Nmap error:", e)
except Exception as e:
    print("Error:", e)


    