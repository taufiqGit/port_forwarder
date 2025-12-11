import os
import time
from sshtunnel import SSHTunnelForwarder
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

def check_connection():
    servers = None
    uptime = 0
    while True:
        if servers and servers.is_active:
            minutes = (uptime / (60)) % 60
            hours = (uptime / (60 * 60)) % 24
            days = (uptime / (60 * 60 * 24)) % 1
            print(
                "Uptime: %d days %d hours %d minutes"
                % (int(days), int(hours), int(minutes))
            )
        else:
            print("connecting... " + time.ctime())
            servers = SSHTunnelForwarder(
                (os.getenv('SSH_HOST'), int(os.getenv('SSH_PORT', '22'))),
                ssh_username=os.getenv("SSH_USER"),
                ssh_password=os.getenv("SSH_PASSWORD"),
                remote_bind_address=("127.0.0.1", int(os.getenv("SSH_ORIGIN_PORT", "5432"))),
            )

            servers.start()

            print("===========================")
            print("PORT: ", servers.local_bind_port)
            print("===========================")

        uptime += 60
        time.sleep(60)


check_connection()