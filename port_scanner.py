import socket

target = input("Enter IP to scan: ")
print(f"Scanning {target}...")

for port in [21, 22, 23, 80, 443, 8080]:
    s = socket.socket()
    s.settimeout(1)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN")
    else:
        print(f"Port {port} is closed")
    s.close()

print("Scan done!")
