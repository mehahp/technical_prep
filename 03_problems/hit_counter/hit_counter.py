"""Design Hit Counter (LeetCode 362) — three approaches, worst to best.

The question: count increments (hits) within a trailing 5-minute (300s) window.
Timestamps arrive in non-decreasing order.
"""

from collections import deque

WINDOW = 300  # seconds


class HitCounterBruteForce:
    """Approach 1: store everything, scan on query.

    hit: O(1) | get_hits: O(n) over all history | memory: unbounded
    """

    def __init__(self):
        self.hits = []

    def hit(self, timestamp: int) -> None:
        self.hits.append(timestamp)

    def get_hits(self, timestamp: int) -> int:
        return sum(1 for t in self.hits if t > timestamp - WINDOW)


class HitCounterQueue:
    """Approach 2: evict expired hits from the front of a queue.

    Hits expire in the same order they arrived (timestamps are non-decreasing),
    so a FIFO queue is the natural fit.

    hit: O(1) | get_hits: amortized O(1) | memory: O(hits inside the window)
    """

    def __init__(self):
        self.hits = deque()

    def hit(self, timestamp: int) -> None:
        self.hits.append(timestamp)

    def get_hits(self, timestamp: int) -> int:
        while self.hits and self.hits[0] <= timestamp - WINDOW:
            self.hits.popleft()
        return len(self.hits)


class HitCounterBuckets:
    """Approach 3: circular buffer of 300 per-second buckets.

    Bucket index = timestamp % 300. A bucket whose stored timestamp doesn't
    match the current one holds data from a previous 300s cycle — reset it.

    hit: O(1) | get_hits: O(300) = O(1) | memory: O(300) regardless of volume
    """

    def __init__(self):
        self.times = [0] * WINDOW
        self.counts = [0] * WINDOW

    def hit(self, timestamp: int) -> None:
        i = timestamp % WINDOW
        if self.times[i] != timestamp:  # stale bucket from an older cycle
            self.times[i] = timestamp
            self.counts[i] = 0
        self.counts[i] += 1

    def get_hits(self, timestamp: int) -> int:
        total = 0
        for i in range(WINDOW):
            if timestamp - self.times[i] < WINDOW:
                total += self.counts[i]
        return total


def run_tests(counter_cls):
    c = counter_cls()
    c.hit(1)
    c.hit(2)
    c.hit(3)
    assert c.get_hits(4) == 3, "all three hits inside window (t-300, t] at t=4"
    c.hit(300)
    assert c.get_hits(300) == 4, "window (0, 300] still includes the hit at t=1"
    assert c.get_hits(301) == 3, "window (1, 301]: the t=1 hit has expired"
    assert c.get_hits(601) == 0, "window (301, 601]: everything has expired"
    c.hit(601)
    c.hit(601)
    assert c.get_hits(601) == 2, "duplicate timestamps must both count"
    print(f"  {counter_cls.__name__}: all tests passed")


if __name__ == "__main__":
    print("Running hit counter tests:")
    for cls in (HitCounterBruteForce, HitCounterQueue, HitCounterBuckets):
        run_tests(cls)
