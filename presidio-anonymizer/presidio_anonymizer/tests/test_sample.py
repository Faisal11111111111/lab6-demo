from presidio_anonymizer.sample import sample_run_anonymizer

def test_sample_run_anonymizer():
    text = "My name is Bond."
    start = 11
    end = 15

    result = sample_run_anonymizer(text, start, end)

    # Verify anonymized text
    assert result.text == "My name is BIP."

    # Verify that there is one item
    assert len(result.items) == 1

    # Each item is an OperatorResult object, so we access attributes with dots
    item = result.items[0]
    assert item.entity_type == "PERSON"
    assert item.text == "BIP"
    assert item.operator == "replace"
    assert item.start == 11
    assert item.end == 14
