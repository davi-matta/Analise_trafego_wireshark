import socket

alvo = "127.0.0.1"
print(f"Iniciando varredura simulada em {alvo}...")

for porta in range(20, 100):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.05)
    sock.connect_ex((alvo, porta))
    sock.close()

print("Varredura concluida.")
