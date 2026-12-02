import requests
import time
import random
from urllib3.util import Retry

def get_with_retry(url, headers, max_retries=5):
    for attempt in range(max_retries + 1):
        time.sleep(1)

        try:
            response = requests.get(
                url,
                headers=headers,
                timeout=15
            )

            if response.status_code not in [429, 500, 502, 503, 504]:
                return response

            if attempt == max_retries:
                return response

            retry_after = Retry().get_retry_after(response)
            wait_time = max(
                retry_after or 0,
                5 * (2 ** attempt) + random.uniform(0, 1)
            )

            print(
                f"HTTP {response.status_code}. "
                f"Retrying in {wait_time:.1f} seconds."
            )

            time.sleep(wait_time)

        except requests.exceptions.RequestException as e:
            if attempt == max_retries:
                raise

            wait_time = 5 * (2 ** attempt)
            print(f"Request failed: {e}. Retrying in {wait_time}s.")
            time.sleep(wait_time)