import pytest

from main import bbs, bbs_animated


@pytest.fixture
def sample_numbers():
    return [5, 1, 4, 2, 8]


def test_bbs_sorts_unsorted_list(sample_numbers):
    frames = list(bbs(sample_numbers))

    assert sample_numbers == [1, 2, 4, 5, 8]
    assert frames[0] == ([5, 1, 4, 2, 8], None, None)
    assert frames[-1][0] == [1, 2, 4, 5, 8]
    assert frames[0][0] is not sample_numbers


def test_bbs_handles_already_sorted_list():
    numbers = [1, 2, 3, 4]
    frames = list(bbs(numbers))

    assert numbers == [1, 2, 3, 4]
    assert frames[-1][0] == [1, 2, 3, 4]


def test_bbs_handles_duplicates_and_negatives():
    numbers = [3, -1, 3, 2, -1]
    frames = list(bbs(numbers))

    assert numbers == [-1, -1, 2, 3, 3]
    assert frames[-1][0] == [-1, -1, 2, 3, 3]


def test_bbs_handles_empty_list():
    numbers = []
    frames = list(bbs(numbers))

    assert numbers == []
    assert frames == [([], None, None)]


def test_bbs_mutates_input_and_yields_snapshots():
    numbers = [4, 3, 2, 1]
    frames = list(bbs(numbers))

    assert numbers == [1, 2, 3, 4]
    assert frames[-1][0] == numbers
    assert all(frame[0] is not numbers for frame in frames)


def test_bbs_animated_uses_configurable_delay(monkeypatch):
    delays = []

    class FakeLive:
        def __init__(self, *args, **kwargs):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

        def update(self, frame):
            pass

    monkeypatch.setattr("main.Live", FakeLive)
    monkeypatch.setattr("main.time.sleep", delays.append)

    bbs_animated([2, 1], delay=0.25)

    assert delays
    assert all(delay == 0.25 for delay in delays)


def test_bbs_animated_rejects_negative_delay():
    with pytest.raises(ValueError, match="delay must be non-negative"):
        bbs_animated([2, 1], delay=-0.1)
