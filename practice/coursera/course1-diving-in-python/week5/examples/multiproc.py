from multiprocessing import Process


def hello(name):
    print("Hello,", name)


if __name__ == "__main__":
    # Spawned children can import this module without starting another process.
    p = Process(target=hello, args=("Andrey",))
    p.start()
    p.join()
