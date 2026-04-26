import requests
import time
from concurrent.futures import ThreadPoolExecutor

API_URL = "http://127.0.0.1:8000/predict"

payload = {
    "text": "The app crashes when I click login"
}

NUM_REQUESTS = 50


def send_request():
    start = time.time()

    try:
        response = requests.post(API_URL, json=payload)
        duration = time.time() - start

        return duration, response.status_code

    except:
        return 0, 500


def run_test():
    print("Starting stress test...")

    with ThreadPoolExecutor(max_workers=10) as executor:
        results = list(executor.map(lambda _: send_request(), range(NUM_REQUESTS)))

    times = [r[0] for r in results]
    success = sum(1 for r in results if r[1] == 200)

    print(f"Total Requests: {NUM_REQUESTS}")
    print(f"Successful: {success}")
    print(f"Failed: {NUM_REQUESTS - success}")
    print(f"Average Time: {sum(times)/len(times):.4f} sec")


if __name__ == "__main__":
    run_test()