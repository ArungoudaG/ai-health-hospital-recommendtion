# ai-health-hospital-recommendtion
# AI Health Symptom Checker — Python Prototype

A runnable prototype implementing the core flow described in the academic
report: chatbot-style symptom input → NLP keyword extraction → condition
matching → precautions output.

## Run it

```
python3 app.py
```

Type symptoms in plain English (e.g. `I have a headache and nausea`).
Type `quit` to exit.

## Run the tests

```
python3 test_app.py
```

## Files

| File                    | Maps to report section                          |
|-------------------------|--------------------------------------------------|
| `knowledge_base.py`     | 5.2 Component 5 (Database) — symptom/condition data |
| `nlp_processor.py`      | 5.2 Component 2 (NLP Processing Module)          |
| `prediction_engine.py`  | 5.2 Component 3 (Disease Prediction Model)       |
| `app.py`                | 5.2 Component 1 (User Interface) + orchestration |
| `test_app.py`           | 5.5 (Integration & Testing phase)                |

## What this honestly is — and isn't

**Is:** A rule-based keyword-matching engine over a small hand-written
knowledge base of 7 conditions. Fully functional, fully tested, safe by
default (flags a high-severity combination and tells the user to seek
emergency care; never claims to diagnose).

**Is not:** A trained machine learning model. The report's Figure 5 cites
91% (Random Forest), 82% (Decision Tree), and 78% (Naive Bayes) accuracy —
those numbers come from *external published studies* (Singh & Kumar 2019;
Chen et al. 2018; Patil & Joshi 2020) on *their own* datasets, not from
code in this repository. Nothing here has been trained or validated
against real patient data, and it should not be presented as having done
so.

## To make this a real ML system (optional next step)

1. Get a real symptom-disease dataset (e.g. the public Kaggle "Disease
   Prediction Using Machine Learning" dataset, ~132 symptoms x 41
   diseases).
2. Train an actual `RandomForestClassifier` from scikit-learn on it,
   with a proper train/test split and cross-validation — then report
   *that* accuracy, honestly, as this system's own number.
3. Replace `prediction_engine.predict()` with a call to
   `model.predict_proba()`, keeping the same `Prediction` output shape
   so `app.py` doesn't need to change.

I can build that if you want — just share or point me to the dataset
you'd like to train on.

## Known limitations (mirrors report Section 6.3)

- Small demo knowledge base (7 conditions) — not clinically comprehensive
- English-only (report specifies multilingual Indian-language support —
  not implemented here)
- No doctor-recommendation/geolocation module (report Component 6 —
  not implemented here; would need a real API key e.g. Google Places)
- No persistent storage/database (report specifies MongoDB — this
  prototype is in-memory only, by design, to stay runnable with zero
  setup)
- Not a substitute for professional medical diagnosis, and the app says
  so on every run
