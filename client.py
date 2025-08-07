import socket, ssl
from threading import Thread

BANNER = """
 █████╗ ███╗   ██╗ ███╗   ██╗ ██████╗ ███╗   ███╗██╗   ██╗███████╗███████╗
██╔══██╗████╗  ██║ ████╗  ██║██╔═══██╗████╗ ████║██║   ██║██╔════╝██╔════╝
███████║██╔██╗ ██║ ██╔██╗ ██║██║   ██║██╔████╔██║██║   ██║█████╗  █████╗  
██╔══██║██║╚██╗██║ ██║╚██╗██║██║   ██║██║╚██╔╝██║██║   ██║██╔══╝  ██╔══╝  
██║  ██║██║ ╚████║ ██║ ╚████║╚██████╔╝██║ ╚═╝ ██║╚██████╔╝███████╗███████╗
╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚══════╝
"""

HOST = input("Enter server IP: ")
PORT = 5555

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

def receive_messages(conn):
    while True:
        try:
            msg = conn.recv(1024).decode()
            if msg:
                print(msg)
        except:
            break

def main():
    with socket.create_connection((HOST, PORT)) as sock:
        with context.wrap_socket(sock, server_hostname=HOST) as conn:
            print("[*] Connected securely to the server.")
            Thread(target=receive_messages, args=(conn,), daemon=True).start()

            while True:
                try:
                    msg = input()
                    if msg:
                        conn.send(msg.encode())
                except KeyboardInterrupt:
                    print("\n[-] Exiting.")
                    break

if __name__ == "__main__":
    print(BANNER)
    main()
