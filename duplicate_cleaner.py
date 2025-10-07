import ctypes
import os
import sys


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False





if __name__ == "__main__":
    try:
        if os.name == 'nt':
            if not is_admin():
                # Re-run the script with admin rights
                ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, __file__, None, 1)
                sys.exit()
    except Exception as e:
        print(f"An error occurred: {e}")


