# DNS and Subdomain Enumeration Tools

This repository contains two Python scripts for DNS and subdomain enumeration: `DNS enu.py` and `SubDomain emu.py`. These tools are designed for network reconnaissance and can help identify DNS records and active subdomains for a given domain.

## Scripts

### 1. DNS Enumeration (`DNS enu.py`)

This script performs DNS enumeration by querying various DNS record types for a specified domain.

#### Description
- Queries for A, AAAA, CNAME, MX, SOA, and TXT records.
- Uses the `dns.resolver` module to perform DNS lookups.
- Prints the results directly to the console.

#### Requirements
- Python 3.x
- `dnspython` library: Install via `pip install dnspython`

#### Usage
1. Run the script: `python "DNS enu.py"`
2. Enter the domain name when prompted (e.g., `example.com`).
3. The script will display the DNS records for the domain.

Example output:
```
A Records for example.com:
 93.184.216.34

MX Records for example.com:
 0 example-com.mail.protection.outlook.com.
```

### 2. Subdomain Enumeration (`SubDomain emu.py`)

This script enumerates subdomains by checking a list of potential subdomains against the target domain using HTTP/HTTPS requests.

#### Description
- Reads a list of subdomains from `subdomains.txt`.
- Checks each subdomain by attempting HTTP and HTTPS connections.
- Uses multithreading for faster scanning.
- Saves discovered subdomains (those returning status code < 400) to `discovered_subdomains.txt`.

#### Requirements
- Python 3.x
- `requests` library: Install via `pip install requests`
- A file named `subdomains.txt` containing a list of potential subdomains (one per line).

#### Usage
1. Ensure `subdomains.txt` exists with subdomain words (e.g., `www`, `mail`, `api`).
2. Run the script: `python "SubDomain emu.py"`
3. Enter the domain name when prompted (e.g., `example.com`).
4. The script will scan and display discovered subdomains.
5. Results are saved to `discovered_subdomains.txt`.

Example output:
```
[+] Discovered subdomain: http://www.example.com
[+] Discovered subdomain: https://mail.example.com

[✔] Scan completed. Results saved to discovered_subdomains.txt
```

## Project Files
- `DNS enu.py`: DNS enumeration script.
- `SubDomain emu.py`: Subdomain enumeration script.
- `subdomains.txt`: List of potential subdomains for enumeration.
- `discovered_subdomains.txt`: Output file for discovered subdomains.
- `Screenshots/`: Directory for storing screenshots (if applicable for future features).

## Notes
- These tools are for educational and ethical purposes only. Ensure you have permission to scan the target domain.
- The subdomain enumeration may take time depending on the number of subdomains in the list and network conditions.
- Customize `subdomains.txt` with relevant subdomain words for better results.

## Installation
1. Clone or download the repository.
2. Install required Python packages:
   ```
   pip install dnspython requests
   ```
3. Run the desired script as described above.