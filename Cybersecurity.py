"""  For Cyber security and Ethical hacking  """

'''OS Module'''
# import os

# print(os.getcwd())
# print(os.listdir("."))


'''Socket Module'''
# import socket

# s = socket.socket()
# print("Socket created")
# s.close()


'''File Handling'''
# with open("log.txt", "r") as file:
#     data = file.read()
#     print(data)


'''Request Library'''
# import requests

# response = requests.get("https://example.com")
# print(response.status_code)


'''Regular Expression'''
# import re

# text = "Server IP: 192.168.1.10"

# result = re.findall(
#     r"\d+\.\d+\.\d+\.\d+", text
# )

# print(result)



'''Write a simple port scanner using sockets:- 1st way'''

# import socket

# # Step 1: Define the target computer
# target = "127.0.0.1"

# # Step 2: Display the scanning message
# print("Starting Port Scanner...")
# print("Scanning target:", target)

# # Step 3: Define the ports to scan
# ports = [22, 80, 443, 3306, 8080]

# # Step 4: Check each port
# for port in ports:

#     # Step 5: Create a TCP socket
#     s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#     # Step 6: Set timeout
#     s.settimeout(1)

#     # Step 7: Try connecting to the port
#     result = s.connect_ex((target, port))

#     # Step 8: Check the result
#     if result == 0:
#         print(f"Port {port} is OPEN")
#     else:
#         print(f"Port {port} is CLOSED or not accessible")

#     # Step 9: Close the socket
#     s.close()

# print("Port scanning completed!")



'''Write a simple port scanner using sockets:- 2nd way'''

# import socket
# from concurrent.futures import ThreadPoolExecutor, as_completed


# def scan_port(host: str, port: int, timeout: float = 0.5) -> tuple[int, bool]:
#     """Attempt a TCP connection to a single port and return (port, is_open)."""
#     try:
#         with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
#             sock.settimeout(timeout)
#             result = sock.connect_ex((host, port))
#             return port, result == 0
#     except socket.gaierror:
#         raise ValueError(f"Could not resolve hostname: {host}")
#     except OSError:
#         return port, False


# def scan_ports(
#     target: str,
#     start_port: int = 1,
#     end_port: int = 1024,
#     timeout: float = 0.5,
#     max_workers: int = 100,
# ) -> list[int]:
#     """Scan a range of TCP ports concurrently and return sorted open ports."""
#     open_ports: list[int] = []

#     with ThreadPoolExecutor(max_workers=max_workers) as executor:
#         futures = {
#             executor.submit(scan_port, target, port, timeout): port
#             for port in range(start_port, end_port + 1)
#         }

#         for future in as_completed(futures):
#             port, is_open = future.result()
#             if is_open:
#                 open_ports.append(port)

#     return sorted(open_ports)


# if __name__ == "__main__":
#     target_host = input("Enter target IP or hostname (e.g., 127.0.0.1): ").strip()
#     start = int(input("Start port (default 1): ") or 1)
#     end = int(input("End port (default 1024): ") or 1024)

#     print(f"\nScanning {target_host} from port {start} to {end}...\n")
#     try:
#         found_ports = scan_ports(target_host, start, end)
#         if found_ports:
#             for p in found_ports:
#                 try:
#                     service = socket.getservbyport(p, "tcp")
#                 except OSError:
#                     service = "unknown"
#                 print(f"Port {p:<5} OPEN ({service})")
#         else:
#             print("No open ports found in the specified range.")
#     except ValueError as err:
#         print(f"Error: {err}")


'''Write a log parser that counts failed logins'''

# # Step 1: Initialize the counter
# failed_count = 0

# # Step 2: Open the log file
# with open("login.log", "r") as file:

#     # Step 3: Read the file line by line
#     for line in file:

#         # Step 4: Check for failed login attempts
#         if "FAILED" in line:

#             # Step 5: Increase the counter
#             failed_count += 1

# # Step 6: Display the result
# print("Total failed login attempts:", failed_count)




failed_users = {}

with open("login.log", "r") as file:

    for line in file:

        if "FAILED" in line:

            username = line.split("user ")[-1].strip()

            if username in failed_users:
                failed_users[username] += 1
            else:
                failed_users[username] = 1

print("Failed login attempts by user:")

for user, count in failed_users.items():
    print(user, ":", count)
