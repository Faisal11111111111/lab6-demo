from presidio_anonymizer.entities import RecognizerResult

def test_intersects_partial_overlap():
    data1 = {"entity_type": "PERSON", "score": 0.8, "start": 0, "end": 10}
    data2 = {"entity_type": "PERSON", "score": 0.8, "start": 5, "end": 12}

    result1 = RecognizerResult.from_json(data1)
    result2 = RecognizerResult.from_json(data2)

    assert result1.intersects(result2) == 5  # Expect overlap of 5 characters

def test_intersects_no_overlap():
    data1 = {"entity_type": "PERSON", "score": 0.8, "start": 0, "end": 5}
    data2 = {"entity_type": "PERSON", "score": 0.8, "start": 10, "end": 15}

    result1 = RecognizerResult.from_json(data1)
    result2 = RecognizerResult.from_json(data2)

    assert result1.intersects(result2) == 0
