import socket

IP_DESTINASION = "192.168.1.139"
PORT = 5005
RECIVE_FOLDER = "recive.zip"

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    print(f" menghubungkan ke ip {IP_DESTINASION}:{PORT}")
    s.connect((IP_DESTINASION,PORT))

    # MENGIRIM PERINTAH KE SERVER
    perintah = "KIRIM_FOLDER"
    print('mengirim perintah ke server....')
    s.sendall(perintah.encode())
    # menummgu dan mengunduh folder yang di kirim dari server
    print("mengunduh folder.zip")
    with open(RECIVE_FOLDER, "wb") as f:
        while True:
            data = s.recv(4096)
            if not data:
                break
            f.write(data)
    print(f"pengunduhan berasil folder {RECIVE_FOLDER}")


    # with open(SEND_FILE, "rb") as f:
    #     print(f"mengirim data file ke ip {IP_DESTINASION}:{PORT}......")
    #     s.sendall(f.read())
    
    # print("pengiriman selesai")
