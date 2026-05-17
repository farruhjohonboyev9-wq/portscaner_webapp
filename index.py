from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import socket

app = FastAPI()
# CORS (frontend ulanishi uchun)






app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.get("/scan")
def scan(ip: str):
    open_ports = []

    for port in range(1, 1025):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.2)

        if s.connect_ex((ip, port)) == 0:
            open_ports.append(port)

        s.close()

    return {"ip": ip, "open_ports": open_ports} 



