from presidio_anonymizer import AnonymizerEngine
from presidio_anonymizer.entities import RecognizerResult, OperatorConfig

def sample_run_anonymizer(text: str, start: int, end: int):
    """
    Refactored version for testability:
    - Accepts parameters instead of using input()
    - Returns the result instead of printing directly
    """
    engine = AnonymizerEngine()
    result = engine.anonymize(
        text=text,
        analyzer_results=[
            RecognizerResult(entity_type="PERSON", start=start, end=end, score=0.8)
        ],
        operators={"PERSON": OperatorConfig("replace", {"new_value": "BIP"})}
    )
    return result


if __name__ == "__main__":
    # Example manual run
    text = "My name is Bond."
    start = 11
    end = 15
    result = sample_run_anonymizer(text, start, end)
    print(result)
