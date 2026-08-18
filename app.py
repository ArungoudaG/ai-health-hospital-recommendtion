"""
app.py

AI Health Symptom Checker — chatbot-style command-line application.

Implements, in simplified single-user form, the flow described in the
report's Section 5.3 (Level 1 DFD):
    1. User enters symptoms through chatbot      -> input()
    2. System processes input through NLP module -> nlp_processor
    3. Matching engine generates predictions      -> prediction_engine
    4. Results combined with precautions          -> format_results()
    5. Final output displayed to user             -> print()

Run with:  python3 app.py
"""

from nlp_processor import extract_symptoms
from prediction_engine import predict, Prediction

DISCLAIMER = (
    "=" * 64 + "\n"
    "  AI HEALTH SYMPTOM CHECKER (prototype)\n"
    "  This tool gives PRELIMINARY, NON-DIAGNOSTIC guidance only.\n"
    "  It is not a substitute for professional medical advice.\n"
    "  If this is a medical emergency, contact local emergency\n"
    "  services immediately.\n"
    + "=" * 64
)

EMERGENCY_SEVERITY = "high"


def format_results(predictions: list[Prediction]) -> str:
    if not predictions:
        return (
            "I couldn't confidently match your description to a condition "
            "in my current knowledge base. This prototype only recognizes "
            "a limited symptom set — please describe your symptoms more "
            "specifically, or consult a healthcare professional directly."
        )

    lines = []
    top = predictions[0]

    if top.severity == EMERGENCY_SEVERITY:
        lines.append(
            "\n*** This combination of symptoms can indicate a MEDICAL "
            "EMERGENCY. ***"
        )
        lines.append(f"Seek immediate care: {top.seek_care_if}\n")

    lines.append("Possible conditions based on what you described:\n")
    for i, p in enumerate(predictions[:3], start=1):
        matched_str = ", ".join(sorted(p.matched_symptoms))
        lines.append(f"{i}. {p.condition}  (match score: {p.confidence:.0%})")
        lines.append(f"   Matched symptoms: {matched_str}")
        lines.append(f"   Severity band: {p.severity}")
        lines.append("   Suggested precautions:")
        for prec in p.precautions:
            lines.append(f"     - {prec}")
        lines.append(f"   See a doctor if: {p.seek_care_if}")
        lines.append("")

    lines.append(
        "Reminder: match score reflects keyword overlap with this "
        "prototype's small demo knowledge base — it is NOT a clinical "
        "probability. Please consult a healthcare professional for an "
        "actual diagnosis."
    )
    return "\n".join(lines)


def run_session():
    print(DISCLAIMER)
    print(
        "\nDescribe your symptoms in your own words "
        "(e.g. 'I have a runny nose and sore throat').\n"
        "Type 'quit' to exit.\n"
    )

    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSession ended.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"quit", "exit", "q"}:
            print("Take care of yourself. Session ended.")
            break

        matched_symptoms = extract_symptoms(user_input)

        if not matched_symptoms:
            print(
                "Bot: I didn't recognize any specific symptoms in that "
                "description. Could you try naming them more directly "
                "(e.g. 'headache', 'fever', 'chest pain')?\n"
            )
            continue

        print(f"Bot: I picked up on: {', '.join(sorted(matched_symptoms))}")
        results = predict(matched_symptoms)
        print("Bot:", format_results(results))
        print()


if __name__ == "__main__":
    run_session()
