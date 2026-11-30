import pytest

from main import bbs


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
