import time
from concurrent.futures import Future, ThreadPoolExecutor


def get_transaction() -> dict[str, int]:
    time.sleep(1)
    return {"amount": 1_000 * 100}  # 1_000 rub in kopecks


def get_usd_rate() -> int:
    time.sleep(2)
    return 5_898  # rate in kopecks


def convert_to_usd(
    transaction_future: Future[dict[str, int]], rate_future: Future[int]
) -> float:
    transaction = transaction_future.result()
    usd_rate = rate_future.result()
    return transaction["amount"] / usd_rate


if __name__ == "__main__":
    with ThreadPoolExecutor() as executor:
        transaction_future = executor.submit(get_transaction)
        usd_rate_future = executor.submit(get_usd_rate)
        amount_in_usd = convert_to_usd(transaction_future, usd_rate_future)
    print(f"We've got ${amount_in_usd}")
