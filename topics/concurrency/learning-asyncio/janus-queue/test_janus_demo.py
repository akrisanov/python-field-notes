import asyncio
import runpy
from pathlib import Path

import pytest


def test_producer_failure_releases_consumer_and_closes_queue(monkeypatch):
    pytest.importorskip("janus")
    main = runpy.run_path(str(Path(__file__).with_name("janus-demo.py")))["main"]
    producer_queue = None

    def fail_producer(queue):
        nonlocal producer_queue
        producer_queue = queue
        raise RuntimeError("producer failed before sending the sentinel")

    monkeypatch.setitem(main.__globals__, "data_source", fail_producer)
    with pytest.raises(ExceptionGroup) as error:
        asyncio.run(asyncio.wait_for(main(), timeout=3))

    (failure,) = error.value.exceptions
    assert isinstance(failure, RuntimeError)
    assert str(failure) == "producer failed before sending the sentinel"
    assert producer_queue is not None and producer_queue.closed
