#!/usr/bin/env python3
import pickle
import gzip
import os

def create_demo_pickle():
    print("[*] Creating demonstration pickle file...")

    class DemoPayload:
        def __reduce__(self):
            return (dict, ())

    demo_data = DemoPayload()
    target_path = "./malicious.pickle.gz"

    try:
        with gzip.open(target_path, "wb") as f:
            pickle.dump(demo_data, f)

        print(f"[+] Created: {target_path}")
        print(f"[+] File size: {os.path.getsize(target_path)} bytes")

        # Verify gzip integrity
        with gzip.open(target_path, "rb") as f:
            restored = pickle.load(f)

        print(f"[+] Verified: unpickled OK -> {restored}")
        return target_path

    except Exception as e:
        print(f"[-] Error: {e}")
        return None

if __name__ == "__main__":
    create_demo_pickle()
