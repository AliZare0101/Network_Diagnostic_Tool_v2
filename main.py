from network_info import show_info_network,mac_address
from connection import get_public_ip
from Advanced_DNS_Lookup import dns_tools
from port_range_scanner import range_port_scanner
from speed_test import speed_test
from report import export_report



#show_menu:
def show_menu():
    print("\n\n========== NETWORK DIAGNOSTIC TOOL ==========")
    print("1. Network Interface Information")
    print("2. check Public IP")
    print("3. Advanced DNS Lookup")
    print("4. Port Range Scanner")
    print("5. Network Speed Test")
    print("6. Export Diagnostic Report")
    print("7. Exit")

    choice = int(input("\nEnter selected option: "))
    return choice


def main():
    while True:
        choice = show_menu()

        if choice == 1:
            show_info_network()
            mac_address()
        elif choice == 2:
            print(get_public_ip())
        elif choice == 3:
            dns_tools()
        elif choice == 4:
            range_port_scanner()
        elif choice == 5:
            print(speed_test())
        elif choice == 6:
            export_report()
        elif choice == 7:
            print("Your selected Exit")
            break
        else:
            print("Invalied option! Please seleted 1 to 7.")
            




    
main()

