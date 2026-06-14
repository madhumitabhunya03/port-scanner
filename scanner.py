import socket


print("WELCOME TO PORT SCANNER")

target_ip= input("enter IP address:  ")
for port in range(7995, 8005):
    scanner = socket.socket()
    scanner.settimeout(1)
    destination = (target_ip, port)

    try:
        scanner.connect(destination)
        print(f"Port {port} is OPEN")
    except:
        print(f"Port {port} is CLOSED")

    scanner.close()


print(f"Scanning target: {target_ip}")




