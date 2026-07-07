import os

def log_event(message):
    os.makedirs("outputs", exist_ok=True)  # auto-create folder
    
    with open("outputs/logs.txt", "a") as f:
        f.write(message + "\n")