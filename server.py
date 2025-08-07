import socket, ssl, threading, json, bcrypt

BANNER = """
 █████╗ ███╗   ██╗ ███╗   ██╗ ██████╗ ███╗   ███╗██╗   ██╗███████╗███████╗
██╔══██╗████╗  ██║ ████╗  ██║██╔═══██╗████╗ ████║██║   ██║██╔════╝██╔════╝
███████║██╔██╗ ██║ ██╔██╗ ██║██║   ██║██╔████╔██║██║   ██║█████╗  █████╗  
██╔══██║██║╚██╗██║ ██║╚██╗██║██║   ██║██║╚██╔╝██║██║   ██║██╔══╝  ██╔══╝  
██║  ██║██║ ╚████║ ██║ ╚████║╚██████╔╝██║ ╚═╝ ██║╚██████╔╝███████╗███████╗
╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚══════╝╚══════╝
"""

HOST = '0.0.0.0'
PORT = 5555

context = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
context.load_cert_chain(certfile='cert.pem', keyfile='key.pem')

clients = []

def load_users():
    with open("users.json", "r") as f:
        return json.load(f)

def broadcast(msg, sender_conn):
    for client, _ in clients:
        if client != sender_conn:
            try:
                client.send(msg)
            except:
                client.close()

def handle_client(conn, addr):
    print(f"[+] Connection from {addr}")
    conn.send(BANNER.encode())

    conn.send(b"Username: ")
    username = conn.recv(1024).decode().strip()
    conn.send(b"Password: ")
    password = conn.recv(1024).decode().strip()

    users = load_users()
    if username in users and bcrypt.checkpw(password.encode(), users[username].encode()):
        conn.send(b"Login successful!\n")
        broadcast(f"[{username}] has joined the chat.\n".encode(), conn)
        clients.append((conn, username))
    else:
        conn.send(b"Invalid credentials.\n")
        conn.close()
        return

    while True:
        try:
            msg = conn.recv(1024)
            if not msg:
                break
            broadcast(f"{username}: ".encode() + msg, conn)
        except:
            break

    conn.close()
    clients.remove((conn, username))
    broadcast(f"[{username}] has left the chat.\n".encode(), conn)

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"[*] Server listening on {HOST}:{PORT}")

        while True:
            client_sock, addr = s.accept()
            conn = context.wrap_socket(client_sock, server_side=True)
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.start()

if __name__ == "__main__":
    main()
