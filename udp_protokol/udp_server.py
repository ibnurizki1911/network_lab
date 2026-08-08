import socket

IP_SERVER = '0.0.0.0'
PORT = 5006

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind((IP_SERVER,PORT))
    print(f"SERVER UDP AKTIF! MENUNGU DATA DARI PORT {PORT}")
    
    while True:
        #  menerima data segaligus alamat pengirim
        data,client_adress = s.recvfrom(1024)

        pesan = data.decode()
        print(f'menerima dari {client_adress}: {pesan}')

        # closure program
        if pesan.lower() == "exit":
            print('server dimatikan')
            break