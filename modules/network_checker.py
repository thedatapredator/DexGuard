import socket

def network_checker():

    hostname = socket.gethostname()

    try:
        ip = socket.gethostbyname(hostname)
    except:
        ip = "Unknown"

    print("\nNetwork Interface Information")
    print("-" * 40)

    print("Hostname:", hostname)
    print("IPv4:", ip)
