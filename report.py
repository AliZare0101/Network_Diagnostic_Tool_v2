from connection import get_public_ip
from speed_test import speed_test

def export_report():
    
    public_ip = get_public_ip()
    speed_result = speed_test()

    with open("network_report.txt","w") as file:

        file.write("NETWORK DIAGNOSTIC REPORT\n")
        file.write("=========================\n")
        file.write(f"Public IP: {public_ip}\n")
        file.write(f"{speed_result}\n")
