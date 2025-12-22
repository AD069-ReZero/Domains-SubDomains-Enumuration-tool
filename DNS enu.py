import dns.resolver

domain = input("Enter a domain name: ")

records =  ('A', 'AAAA', 'CNAME', 'MX', 'SOA', 'TXT')

resolver = dns.resolver.Resolver()
for record in records:
    try:
        answers = resolver.resolve(domain, record)
    except dns.resolver.NoAnswer:
        continue 
    print(f"\n{record} Records for {domain}:")
    for data in answers:
        print(f" {data}")   
