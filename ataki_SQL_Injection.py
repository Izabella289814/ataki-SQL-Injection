import requests

#adres testowanej aplikacji
TARGET_URL = "http://127.0.0.1:5000/login"

#przykladowe payloady wykorzystywane do sprawdzenia uslugi danych wejsciowych
payloads = [
    "'",
    '"',
    "' OR '1'='1",
    "';--"
]

#glowne fragmenty bledow SQL
ERROR_PATTERNS = [
    "sql syntax",
    "mysql",
    "postgresql",
    "sqlite",
    "oracle",
    "database error",
    "odbc",
    "unclosed quotation mark",
]

def check_response(response_text):
    text = response_text.lower()
    for pattern in ERROR_PATTERNS:
        if pattern in text:
            return True, pattern
    return False, None

def test_post_parameters():
    for pay in payloads:
        data = { "username": pay, "password": "test" }
        try:
            response = requests.post(TARGET_URL, data=data, timeout=10)
            vulnerable, pattern  = check_response(response.text)
            print(f"\nPayload: {pay}")
            print(f"\nStatus: {response.status_code}")

            if vulnerable:
                print(f"mozliwy problem z obsluga danych wejsciowych")
                print(f"wykryto wzorzec: {pattern}")
            else:
                print(f"nie znaleziono typowych komunikatow bledow SQL")

        except requests.RequestException as e:
            print(f"blad polaczenia: {e}")

if __name__ == "__main__":
    test_post_parameters()