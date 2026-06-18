import socket  # Import the library needed for network connections (creates the digital "phone")
import sys     # Import the library to interact with the system (used here for printing errors)

# ==============================================================================
# Part 1: The Core Scanner Function
# Purpose: This function attempts to make a connection to ONE specific port.
# ==============================================================================
def scan_port(target: str, port: int) -> str:
    """
    Scans a single port on the target IP.
    Returns 'open' if the connection succeeds, 'closed' otherwise.
    """
    
    # 1. Create a socket object
    # socket.AF_INET:   Tells Python to use IPv4 addresses (e.g., 192.168.1.1).
    # socket.SOCK_STREAM: Tells Python to use TCP (Transmission Control Protocol).
    #                     TCP is reliable and connection-oriented.
    
    #AF_INET sets the address family to IPv4 (standard IP addresses). 
    # SOCK_STREAM sets the protocol to TCP,
    # which we need because we are looking for services that establish a reliable connection
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # 2. Set a timeout (Critical for performance)
    # Without this, the script might hang for 30-60 seconds on a single "filtered" port.
    # 0.5 seconds is enough time for a local network to respond.
    s.settimeout(0.5)

    try:
        # 3. Attempt the Connection (The "TCP 3-Way Handshake")
        # We try to connect to the (IP, Port) tuple.
        # If the port is OPEN, the target sends back a SYN-ACK packet.
        # If the connection succeeds, code execution continues to the next line.
        s.connect((target, port))
        status = "open"

    except socket.error:
        # 4. Handle Failure
        # If the connection fails (Connection Refused or Timeout), Python raises an error.
        # This usually means the port is CLOSED or blocked by a firewall.
        status = "closed"
        
    finally:
        # 5. Resource Management (Best Practice)
        # The 'finally' block ALWAYS runs, whether the scan succeeded or failed.
        # We must close the socket to free up the computer's memory and network handles.
        s.close()
        
    return status

# ==============================================================================
# Part 2: The Manager Function
# Purpose: Loops through a list of ports and aggregates the results.
# ==============================================================================
def scan_ports(target: str, ports: list[int]) -> list[dict]:
    """
    Scans a list of ports on a target IP.
    Returns a list of dictionaries containing port numbers and their status.
    """
    
    results = [] # Initialize an empty list to store our "report cards" for each port
    
    print(f"Starting scan on target: {target} with {len(ports)} ports...")
    
    # Iterate through every port number provided in the list
    for port in ports:
        try:
            # Call our helper function to check this specific port
            status = scan_port(target, port)
            
            # Create a dictionary entry for this result
            # Example: {'port': 80, 'status': 'open'}
            result_entry = {"port": port, "status": status}
            
            # Add this result to our main list
            results.append(result_entry)
            
            # Print immediate feedback so the user knows the script is working
            print(f"  Port {port}: {status}")

        except Exception as e:
            # Safety Net: If a weird error happens (not a network error, but a code/system error),
            # we catch it here so the loop doesn't crash completely.
            # file=sys.stderr ensures the error prints even if we redirect standard output.
            print(f"Error scanning port {port}: {e}", file=sys.stderr)
            results.append({"port": port, "status": "error"})
            
    print("Scan complete.")
    return results

# ==============================================================================
# Part 3: Execution Block
# Purpose: Defines the target and ports, and runs the program.
# ==============================================================================
if __name__ == "__main__":
    # CONFIGURATION
    # The IP address of the machine we want to scan.
    # '127.0.0.1' is Localhost (your own computer). 
    # '192.168.x.x' is a device on your local network.
    TARGET_IP = '192.168.134.1' 
    
    # LIST OF COMMON PORTS TO SCAN
    # We chose these because they represent common services hackers look for.
    PORTS_TO_SCAN = [
        21,   # FTP (File Transfer Protocol - often insecure)
        22,   # SSH (Secure Shell - remote login)
        23,   # Telnet (Unencrypted remote login - very insecure)
        25,   # SMTP (Email sending)
        80,   # HTTP (Websites - unencrypted)
        110,  # POP3 (Email receiving)
        143,  # IMAP (Email receiving)
        443,  # HTTPS (Websites - encrypted)
        3389, # RDP (Remote Desktop - Windows)
        65432 # Custom Port (Likely used for our specific lab/server exercise)
    ]

    # RUN THE SCAN
    # We pass our configuration into the manager function.
    scan_results = scan_ports(TARGET_IP, PORTS_TO_SCAN)

    # PRINT THE FINAL REPORT
    # This section formats the data into a clean, readable table.
    print("\n" + "="*30)
    print(f"Final Scan Results for {TARGET_IP}")
    print("="*30)
    
    for item in scan_results:
        # f-string formatting:
        # {item['status'].upper()} turns "open" into "OPEN"
        # \t adds a tab character for alignment
        print(f"Port {item['port']}:\t{item['status'].upper()}")