"""
test_app.py

Basic automated tests. Run with:  python3 -m pytest test_app.py -v
(or:  python3 test_app.py  for a plain run without pytest installed)
"""

from nlp_processor import extract_symptoms
from prediction_engine import predict
from app import format_results, EMERGENCY_SEVERITY


def test_extracts_single_word_symptom():
    assert "fatigue" in extract_symptoms("I've been feeling really tired and fatigue")


def test_extracts_multiword_symptom():
    symptoms = extract_symptoms("I have chest pain and shortness of breath")
    assert "chest pain" in symptoms
    assert "shortness of breath" in symptoms


def test_ignores_stopwords_only_text():
    assert extract_symptoms("I am feeling since a bit") == set()


def test_prediction_ranks_best_match_first():
    symptoms = {"runny nose", "sneezing", "sore throat"}
    results = predict(symptoms)
    assert results[0].condition == "Common Cold"


def test_no_match_returns_empty_list():
    results = predict({"nonexistent symptom"})
    assert results == []


def test_emergency_condition_flagged_high_severity():
    symptoms = {"chest pain", "shortness of breath"}
    results = predict(symptoms)
    assert results[0].severity == EMERGENCY_SEVERITY


def test_emergency_banner_appears_in_output():
    symptoms = {"chest pain", "shortness of breath"}
    results = predict(symptoms)
    output = format_results(results)
    assert "MEDICAL EMERGENCY" in output


def test_no_match_message_is_safe_fallback():
    output = format_results([])
    assert "consult" in output.lower()


if __name__ == "__main__":
    # Plain runner if pytest isn't available in the environment
    import sys
    tests = [obj for name, obj in list(globals().items()) if name.startswith("test_")]
    passed, failed = 0, 0
    for t in tests:
        try:
            t()
            print(f"PASS: {t.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {t.__name__} -> {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
