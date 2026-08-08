import socket


IP_CLIENT = "192.168.1.143"
PORT = 5006

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:

    print("masukan pesan anda")
    print("ketik 'exit' untuk keluar")

    while True:
        pesan = input("masukan pesan: ")

        # di udp mengunakan sendto yang wajib menyertakan ip dan port tujuan
        s.sendto(pesan.encode(),(IP_CLIENT,PORT))

        # exit
        if pesan.lower() == "exit":
            break