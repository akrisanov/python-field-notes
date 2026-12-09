from concurrent.futures import ThreadPoolExecutor


def count(_):
    return 1


if __name__ == "__main__":
    # Work can run concurrently, but map still yields results in input order.
    with ThreadPoolExecutor() as executor:
        counter = sum(executor.map(count, range(2)))
    print(f"Counter: {counter}")
