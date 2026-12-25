import subprocess


def speed_test():
    print("\n\n------------ NETWORK SPEED TEST ------------\n")

    try:
        result = subprocess.run(["speedtest-cli","--simple"],capture_output=True,text=True,timeout=120)
    except FileNotFoundError:
        print("Internet connection error!")
        return None
    except subprocess.TimeoutExpired:
        print(">>. Error timeout - please try again...")
        return None


    if result.returncode == 0:
        return result.stdout
    else:
        print("Speed test failed!")
        return result.stderr




