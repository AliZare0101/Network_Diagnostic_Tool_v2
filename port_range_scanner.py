import socket



def range_port_scanner():
    port_domain = input("Enter IP or Domain name:")

    start_port = int(input("\nEnter start port: "))
    end_port = int(input("\nEnter end port: "))

    for port in range(start_port,end_port + 1):

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)


        try:
            result = sock.connect_ex((port_domain,port))

            if  result == 0:
                print(f">.{port} Port OPEN.")
            elif result == 111:
                print(f">.{port} Port CLOSED.")
            else:
                print(f">.{port} Port Filtered or Unknown.")

            
        except socket.gaierror:
            print("Invalied IP or Domain.")
            return
        except socket.timeout:
            print("Connection Timeout!")    
        finally:
            sock.close()
            











