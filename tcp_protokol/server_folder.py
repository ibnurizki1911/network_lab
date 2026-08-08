import socket 
import zipfile
import os

IP_SERVER = "0.0.0.0"
PORT = 5005
SEND_FOLDER = "data"
ZIP_NAME = "kirim.zip"

def buat_zip(part_folder,name_zip):
    with zipfile.ZipFile(name_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root,dirs,files in os.walk(part_folder):
            for file in files:
                zipf.write(os.path.join(root, file),
                os.path.relpath(os.path.join(root, file),
                os.path.join(part_folder, '..')))

with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
    s.bind((IP_SERVER,PORT))
    s.listen(1)
    print(f"Server active! menungu perintah di port:{PORT}....")

    koneksi,adress_clinet = s.accept()
    with koneksi:
        print(f"terhubung dengan ip {adress_clinet}")

        # mendapat perintah dari client
        perintah = koneksi.recv(1024).decode()
        print('menerima perintah :',perintah)

        if perintah == "KIRIM_FOLDER":
             print('mengkompres file...')
             buat_zip(SEND_FOLDER,ZIP_NAME)
             print(f'send foder {ZIP_NAME}')
             with open(ZIP_NAME, "rb") as f:
                    koneksi.sendall(f.read())
             print('send sucsesfully')
            #  menghapus file zip sementara
             if os.path.exists(ZIP_NAME):
                  os.remove(ZIP_NAME)
        else:
             print("perintah tidak dikenali")
                 



