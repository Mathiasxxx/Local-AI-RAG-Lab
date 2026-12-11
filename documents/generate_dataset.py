with open("nordic-77-large.txt", "w", encoding="utf-8") as f:
    for i in range(1, 2001):
        f.write(f"""
Network Site: SITE-{i:04d}
Hostname: SW-{i:04d}
Management IP: 10.50.{i // 256}.{i % 256}
Management VLAN: 50
Routing Protocol: OSPF
Status: Operational
------------------------------
""")

        if i == 1000:
            f.write("""
PROJECT NORDIC-77
Hostname: NORDIC-CORE-01
Management IP: 10.77.99.254
Management VLAN: 99
Department: Network Administration
------------------------------
""")

print("Document created successfully!")
