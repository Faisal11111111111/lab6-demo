import pytest
from presidio_anonymizer.entities.engine.recognizer_result import RecognizerResult


def create_recognizer_result(entity_type, score, start, end):
    """Helper to create RecognizerResult objects for testing."""
    data = {
        "entity_type": entity_type,
        "score": score,
        "start": start,
        "end": end
    }
    return RecognizerResult.from_json(data)


@pytest.mark.parametrize(
    "start1, end1, start2, end2, expected",
    [
        (0, 10, 11, 20, 0),   # no overlap (touching boundary)
        (0, 10, 5, 15, 5),    # partial overlap
        (0, 10, 0, 10, 10),   # full overlap (identical)
        (0, 10, 2, 8, 6),     # complete containment
        (5, 15, 0, 5, 0),     # exact-touch (end == start)
    ],
)
def test_intersects(start1, end1, start2, end2, expected):
    r1 = create_recognizer_result("PERSON", 0.8, start1, end1)
    r2 = create_recognizer_result("PERSON", 0.8, start2, end2)
    assert r1.intersects(r2) == expected
