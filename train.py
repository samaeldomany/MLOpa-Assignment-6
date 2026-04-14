import os
import time

def run_training():
    os.makedirs("logs", exist_ok=True) 
    
    time.sleep(2) 
    print("Error: CUDA Out of Memory (OOM) detected.")
    
    with open("logs/error_logs.txt", "w") as f: 
        f.write("Training failed at epoch 5 due to GPU memory limitations.\n")
        f.write("Check system requirements for 'cloud-gpu'.\n")
    
    exit(1) 

run_training()