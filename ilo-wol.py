import socket

MAC = "F4:03:43:55:51:53"
BROADCAST_IP = "192.168.1.255"
PORT = 9  # стандартный WoL порт

mac_bytes = bytes.fromhex(MAC.replace(":", "").replace("-", ""))
magic_packet = b'\xff' * 6 + mac_bytes * 16

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
sock.sendto(magic_packet, (BROADCAST_IP, PORT))
sock.close()

print("Magic packet отправлен")
