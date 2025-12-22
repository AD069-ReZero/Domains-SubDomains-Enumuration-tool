import requests
import threading

domain = input("Enter a domain name: ").strip()

with open ("subdomains.txt", "r") as file:
    subdomains = file.read().splitlines()
discovered_subdomains = []
lock = threading.Lock()
def check_subdomain(subdomain):
    urls = [
        f"http://{subdomain}.{domain}",
        f"https://{subdomain}.{domain}"
    ]

    for url in urls:
        try:
            response = requests.get(url, timeout=3)
            if response.status_code < 400:
                print("[+] Discovered subdomain:", url)
                with lock:
                    discovered_subdomains.append(url)
                break
        except requests.RequestException:
            pass

threads = []
for subdomain in subdomains:
    thread = threading.Thread(target=check_subdomain, args=(subdomain,))
    threads.append(thread)
    thread.start()

for thread in threads:
        thread.join()

with open("discovered_subdomains.txt", "w") as f:
    for subdomain in discovered_subdomains:
        f.write(subdomain + "\n")


print("\n[✔] Scan completed. Results saved to discovered_subdomains.txt")
