from filters import extract_keywords
from rule_engine import get_rule_based_response

def get_response(message, language):

    crop, topic = extract_keywords(message)

    response = get_rule_based_response(crop, topic)

    if response:
        return response

    return "क्षमस्व, या प्रश्नाचे उत्तर माझ्या डेटाबेसमध्ये उपलब्ध नाही."