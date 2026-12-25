import urllib.request


def get_public_ip():
    print("\n\n------------ TEST CONNECTION ------------\n")

    try:
        with  urllib.request.urlopen("https://checkip.amazonaws.com",timeout=5) as url_request:

            public_ip = url_request.read().decode().strip()
            return f">. Public IP: {public_ip}"

    except urllib.error.URLError as error:
        print(f"connection Error: {error}")

    except TimeoutError:
        print("Request time out!")

    


