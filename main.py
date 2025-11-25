import socket
import threading
import os
import time

HOST = '0.0.0.0'
PORT = 1337

FLAG = os.getenv('FLAG', 'BCT{TEST_FLAG_LOCALLY}')

QUESTIONS = [
    (
        "[1] What's the username of the criminal? (answer in one word)",
        "glazedghost"
    ),
    (
        "[2] What's his favourite desert place? (answer is one word)",
        "crumble"
    ),
    (
        "[3] What is the closest branch to the location we provided in the challenge image? (answer format: areaname branch)",
        "f11 branch"
    )
]

def handle_client(conn, addr):
    print(f"[+] New connection from {addr}")

    try:
        intro = (
            "Welcome, Investigator.\n"
            "We’ve lost the track of our suspect. Answer correctly to proceed.\n\n"
            "ANSWER FORMAT:\n"
            "- all answers must be in lowercase\n"
            "- no symbols\n"
            "- spell out the full answer (no abbreviations)\n"
            "---------------------------------------------------\n\n"
        )
        conn.sendall(intro.encode())

        for question, expected in QUESTIONS:
            conn.sendall(f"{question}\n> ".encode())

            user_input = conn.recv(1024).decode().strip()
            if not user_input:
                return

            if user_input.lower() == expected.lower():
                conn.sendall(b"\nCorrect.\n\n")
                time.sleep(0.2)
            else:
                conn.sendall(b"\nIncorrect. Connection terminated.\n")
                return

        final_msg = f"You've restored the suspect's trail. FLAG: {FLAG}\n"
        conn.sendall(final_msg.encode())

    except Exception as e:
        print(f"[-] Error handling {addr}: {e}")

    finally:
        conn.close()
        print(f"[-] Connection closed for {addr}")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"[+] Listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            handler = threading.Thread(target=handle_client, args=(conn, addr))
            handler.daemon = True
            handler.start()

if __name__ == "__main__":
    main()
