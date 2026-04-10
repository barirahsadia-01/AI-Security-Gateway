from presidio_analyzer import AnalyzerEngine, PatternRecognizer, Pattern
from presidio_anonymizer import AnonymizerEngine

analyzer = AnalyzerEngine()
anonymizer = AnonymizerEngine()

# Custom: Pakistan Phone Number
pk_phone = PatternRecognizer(
    supported_entity="PK_PHONE",
    patterns=[Pattern("PK_PHONE", r"\b03\d{9}\b", 0.85)]
)
analyzer.registry.add_recognizer(pk_phone)

# Custom: API Key
api_key = PatternRecognizer(
    supported_entity="API_KEY",
    patterns=[Pattern("API_KEY", r"sk-[a-zA-Z0-9]{32,}", 0.9)]
)
analyzer.registry.add_recognizer(api_key)

def detect_pii(text):
    return analyzer.analyze(text=text, language="en")

def mask_pii(text, pii_results):
    if not pii_results:
        return text
    result = anonymizer.anonymize(text=text, analyzer_results=pii_results)
    return result.text