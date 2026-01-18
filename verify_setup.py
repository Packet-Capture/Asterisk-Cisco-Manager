import os
import sys

def verify():
    print("Verifying Project Setup...")
    
    # 1. Check Directories
    dirs = ['output', 'templates', 'static', 'routes', 'services']
    for d in dirs:
        if os.path.exists(d):
            print(f"[OK] Directory '{d}' exists.")
        else:
            print(f"[FAIL] Directory '{d}' missing.")

    # 2. Check Imports
    try:
        import flask
        print(f"[OK] Flask imported.")
    except ImportError:
        print(f"[WARN] Flask not installed (expected in dev env if not running pip install yet).")

    try:
        from services.config_generator import ConfigGenerator
        print(f"[OK] ConfigGenerator imported.")
        
        # 3. Test Config Generation
        gen = ConfigGenerator('output')
        path = gen.generate_config('00:11:22:33:44:55', '1001', '127.0.0.1', 'LOAD123')
        if os.path.exists(path):
            print(f"[OK] Config generated at {path}")
            # Clean up
            os.remove(path)
        else:
            print(f"[FAIL] Config generation failed.")
            
    except Exception as e:
        print(f"[FAIL] Error testing ConfigGenerator: {e}")

    print("Verification Complete.")

if __name__ == "__main__":
    verify()
