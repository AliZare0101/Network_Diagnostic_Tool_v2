import socket


def dns_tools():
    print("\n\n------------ ADVANCED DNS LOOKUP ------------\n")

    name_d = input("Enter domain name: ")

    info = socket.getaddrinfo(name_d,80)



    ip_addresses = set()
    
    for family,sokettype,proto,canonname,sokaddr in info:

        ip_addresses.add((family,sokaddr[0]))

        if family == socket.AF_INET:
            print(f"IPv4: {sokaddr[0]}")
        elif family == socket.AF_INET6:
            print(f"IPv6: {sokaddr[0]}")
        else:
            print("not found!")


