"""
knowledge_base.py

Symptom -> Condition mapping data for the AI Health Symptom Checker.

This is a small, hand-curated demo dataset — NOT a trained ML model and
NOT validated medical data. It exists so the system architecture described
in the project report (NLP module -> matching engine -> precaution output)
has something real to run against.

Structure:
    CONDITIONS: dict[condition_name] -> {
        "symptoms": set of symptom keywords associated with this condition,
        "precautions": list of general self-care suggestions,
        "severity": "low" | "medium" | "high"  (drives urgency messaging),
        "seek_care_if": short string describing red-flag escalation criteria
    }

Extending this file (e.g. adding more conditions/symptoms/languages) is the
correct place to grow the system's coverage per Section 6.4 of the report
("Expanded Disease Coverage").
"""

CONDITIONS = {
    "Common Cold": {
        "symptoms": {
            "runny nose", "sneezing", "sore throat", "cough",
            "mild fever", "congestion", "headache", "fatigue",
        },
        "precautions": [
            "Rest and stay hydrated",
            "Warm salt-water gargle for sore throat",
            "Use steam inhalation for congestion",
            "Over-the-counter cold remedies if needed (check with a pharmacist)",
        ],
        "severity": "low",
        "seek_care_if": "symptoms last more than 10 days or fever exceeds 102°F (38.9°C)",
    },
    "Seasonal Flu": {
        "symptoms": {
            "high fever", "body ache", "chills", "fatigue",
            "dry cough", "headache", "sore throat", "weakness",
        },
        "precautions": [
            "Rest and isolate to avoid spreading illness",
            "Drink plenty of fluids",
            "Monitor temperature regularly",
            "Use fever-reducing medication as directed on the label",
        ],
        "severity": "medium",
        "seek_care_if": "difficulty breathing, chest pain, or symptoms worsen after initial improvement",
    },
    "Migraine": {
        "symptoms": {
            "severe headache", "nausea", "sensitivity to light",
            "sensitivity to sound", "throbbing pain", "vomiting", "blurred vision",
        },
        "precautions": [
            "Rest in a dark, quiet room",
            "Apply a cold compress to the forehead",
            "Stay hydrated",
            "Track and avoid known triggers (certain foods, stress, sleep patterns)",
        ],
        "severity": "medium",
        "seek_care_if": "this is the 'worst headache of your life', or it comes with confusion, numbness, or slurred speech",
    },
    "Gastroenteritis": {
        "symptoms": {
            "diarrhea", "vomiting", "stomach pain", "nausea",
            "abdominal cramps", "mild fever", "loss of appetite", "dehydration",
        },
        "precautions": [
            "Sip oral rehydration solution or clear fluids frequently",
            "Eat bland foods (rice, banana, toast) once tolerated",
            "Avoid dairy, caffeine, and fatty foods until recovered",
            "Wash hands frequently to avoid spreading infection",
        ],
        "severity": "medium",
        "seek_care_if": "signs of severe dehydration, blood in stool, or symptoms persist beyond 2-3 days",
    },
    "Allergic Rhinitis": {
        "symptoms": {
            "sneezing", "itchy eyes", "runny nose", "nasal congestion",
            "watery eyes", "itchy throat", "postnasal drip",
        },
        "precautions": [
            "Identify and avoid known allergens",
            "Keep windows closed during high pollen periods",
            "Use a saline nasal rinse",
            "Antihistamines may help (consult a pharmacist for dosing)",
        ],
        "severity": "low",
        "seek_care_if": "breathing becomes difficult or symptoms significantly affect daily activity",
    },
    "Tension Headache": {
        "symptoms": {
            "mild headache", "dull pain", "pressure around head",
            "neck tightness", "scalp tenderness", "fatigue",
        },
        "precautions": [
            "Rest and reduce screen time",
            "Gentle neck and shoulder stretches",
            "Stay hydrated",
            "Manage stress through relaxation techniques",
        ],
        "severity": "low",
        "seek_care_if": "headaches become frequent, severe, or are accompanied by vision changes",
    },
    "Possible Cardiac Concern": {
        "symptoms": {
            "chest pain", "shortness of breath", "left arm pain",
            "cold sweat", "jaw pain", "dizziness", "chest tightness",
        },
        "precautions": [
            "This symptom combination can indicate a medical emergency",
            "Do not drive yourself — call local emergency services immediately",
            "Chew an aspirin only if advised by emergency medical personnel",
        ],
        "severity": "high",
        "seek_care_if": "ALWAYS — treat this combination as an emergency and seek immediate care",
    },
}

# Flat set of every known symptom keyword, used by the NLP matcher
ALL_SYMPTOM_KEYWORDS = sorted({s for c in CONDITIONS.values() for s in c["symptoms"]})
