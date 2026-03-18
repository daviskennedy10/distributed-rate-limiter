import requests
import threading

URL = "http://127.0.0.1:8000/request"

def send_request(user_id):
    response = requests.post(URL, json={"user_id": user_id})
    print(response.json())

threads = []

# Simulate 10 concurrent requests
for _ in range(10):
    t = threading.Thread(target=send_request, args=("user1",))
    threads.append(t)
    t.start()

for t in threads:
    t.join()