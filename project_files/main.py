import os
import ipaddress

address_context: str = ""
interface_group: str = ""
ip_interface: str = ""
port_name: str = "pkt1"
ip_address: str = "127.0.0.1"
prefix: int = 0
ceName: str = ""
vlan_tag: int = 0
zone: int = 0
zone_id: int = 0
sip_sig_port: int = 0
ip_interface_group_name: str = ""
ip_addressV4: str = ""
port_number: int = 5060
transport_protocols_allowed: str = "sip-udp"
sip_trunk_group: str = ""
media_int_groupName: str = ""
session_keepalive: int = 0
ingress_ipPrefix: str = "127.0.0.1"
ingress_prefix: int = 0
ip_peer: str = ""
routing_label: str = ""
routing_label_route: int = 0
trunk_group: str = ""
prefix_match: int = 0

def is_valid_ip(ip_string):
    try:
        ipaddress.ip_address(ip_string)
        return True
    except ValueError:
        return False

def getAddressContext():
    global address_context
    address_context = input("Enter the address context: ")
    return address_context

def getInterfaceGroup():
    global interface_group
    interface_group = input("Enter the interface group: ")
    return interface_group

def getIPInterface():
    global ip_interface
    ip_interface = input("Enter the IP interface : ")
    return ip_interface

def getPortName():
    global port_name
    port_name = input("Enter the port name (default 'pkt1'): ")
    if port_name == "":
        port_name = "pkt1"
    return port_name

def getIPAddress():
    global ip_address
    while True: # reference the ip address library to check valid
        ip_address = input("Enter the core side IP address: ")
        if is_valid_ip(ip_address):
            return ip_address
        else:
            print("Not a valid address, try again: ")

def getPrefix():
    global prefix
    while True:
        prefix = input("Enter the subnet prefix: /")
        prefix = int(prefix)  # Convert string to integer
        if prefix <= 30:
            return prefix
        else:
            print("Prefix must be between 0 and 32, try again: /")


def standard_route():
    os.system('cls')
    getAddressContext()
    getInterfaceGroup()
    getIPInterface()
    getPortName()
    getIPAddress()
    getPrefix()

def future_1():
    print("Future 1")

def future_2():
    print("Future 2")

def future_3():
    print("Future 3")

menu_options = {
    1: standard_route,
    2: future_1,
    3: future_2,
    4: future_3,
}

print("******************************************")
print("******** Ribbon Script Generator *********")
print("*********** Dave Graham v0.1 *************")
print("******************************************\n")

print("1. Create Standard Route Number Match/Route\n")
print("2. Future use\n")
print("3. Future use\n")
print("4. Future use\n")

# Get and validate user input
try:
    choice = int(input("Select an option (1-4): "))
    if choice in menu_options:
        menu_options[choice]()  # Execute the mapped function
    else:
        print("Invalid selection. Please choose 1-4.")
except ValueError:
    print("Invalid input. Please enter a number.")



