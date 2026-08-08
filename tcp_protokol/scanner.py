import matplotlib.pyplot as plt
import socket

class networkScaner:
    def __init__(self,target_ip):
        self.target_ip = target_ip
        self.scan_results = {}
        self.Banners = {}


    def scan_ports(self, port_list):
        print((f'mulai memindai target {self.target_ip}....\n '))

        for port in port_list:
            # membuat oject soket tcp
            with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as s:
                s.settimeout(3.0)
                result_status = s.connect_ex((self.target_ip,port))
                
                if result_status == 0:
                    self.scan_results[port] = "terbuka"
                    # PROSES BANNER GRABBING 
                    try:
                        # mengirim umpan text  kosong
                        s.send(b"HEAD / HTTP / 1.1 \r\n\r\n")
                        # membaca balasan data mentah
                        row_data = s.recv(1024)
                        # ubah data biner
                        banner_text = row_data.decode('utf-8', errors='ignore').strip()
                        # mengambil baris pertama
                        self.Banners[port] = banner_text.split('\n')[0]

                    except socket.timeout:
                        # port terbuka tetapi tidak mengirim banner
                        self.Banners[port] = "terbuka, tidak mengirim banner(timeout)"
                    except Exception as e:
                        self.Banners[port] = f"gagal  mengambil banner: {e}"

                else:
                    self.scan_results[port] = 'tertutup'
                    self.Banners[port] = "-"
                
                # memcetak hasil ke terminal
                print (f"Port {port}: {self.scan_results.keys()} ")
                if self.scan_results[port] == "terbuka":
                    print(f" Banner: {self.Banners[port]}")




    def grafik(self):

        ports = [f"Port {p}" for p in self.scan_results.keys()]
        statuses = list(self.scan_results.values())

        kondisi_angka = [1 if status == 'terbuka' else 0 for status in statuses]
        plt.figure(figsize=(4,2)) 
        colors = ['g' if k == 1 else 'r' for k in kondisi_angka]

        plt.bar(ports, 1, color=colors)
        plt.title(f'hasil scan keamanan ip:{self.target_ip}')
        plt.ylabel("Status (green = terbuka red = tertutup)")
        plt.ylim(0,1.5)

        plt.show()



targer_legal = networkScaner("192.168.1.139")

targer_legal.scan_ports([21,22,80,90,5005,9929])

targer_legal.grafik()