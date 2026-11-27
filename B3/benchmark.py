import concurrent.futures
import time
import urllib.request
import json
import sys

url = sys.argv[1]
requests = int(sys.argv[2])
concurrency = int(sys.argv[3])
label = sys.argv[4]

def fetch(_):
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.status

start = time.perf_counter()
with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
    statuses = list(pool.map(fetch, range(requests)))
elapsed = time.perf_counter() - start

result = {
    "label": label,
    "url": url,
    "requests": requests,
    "concurrency": concurrency,
    "elapsed_seconds": elapsed,
    "requests_per_second": requests / elapsed,
    "success_count": sum(status == 200 for status in statuses),
}
print(json.dumps(result))
