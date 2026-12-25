import socket
import psutil



def show_info_network():

    print("\n\n------------ NETWORK INTERFACE INFORMATION ------------\n")

    host_name = socket.gethostname()
    print(f"Host Name: {host_name}")

    local_ip_addr = socket.gethostbyname(host_name)
    print(f"Local IP Address: {local_ip_addr}")




#
def mac_address():
    print("\n\n------------ NETWORK INTERFACE INFORMATION ------------\n")

    interface = psutil.net_if_addrs()


    for interface_name,addresses in interface.items():

        for addr in addresses:
            if addr.family == psutil.AF_LINK:
                print(f">.Name Interface: {interface_name}")
                print(f">.Mac Address: {addr.address}")

