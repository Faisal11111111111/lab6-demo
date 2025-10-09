from presidio_anonymizer.entities import RecognizerResult

if __name__ == "__main__":
    data1 = {"entity_type": "PERSON", "score": 0.8, "start": 0, "end": 10}
    result1 = RecognizerResult.from_json(data1)

    data2 = {"entity_type": "PERSON", "score": 0.8, "start": 5, "end": 12}
    result2 = RecognizerResult.from_json(data2)

    overlap = result1.intersects(result2)
    print(f"Overlap length: {overlap}")
