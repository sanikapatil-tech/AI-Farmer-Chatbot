def extract_keywords(question):

    question = question.strip().lower()

    # -------------------------
    # Crop Keywords
    # -------------------------

    crops = {

        "गहू": [
            "गहू","गव्ह","गव्हाचा","गव्हाची","गव्हाला","गव्हासाठी",
            "wheat","गेहूं"
        ],

        "ऊस": [
            "ऊस","उस","उसाचा","उसाची","उसाला","उसासाठी",
            "sugarcane","cane"
        ],

        "कापूस": [
            "कापूस","कापसा","कापसाचा","कापसाची","कापसाला","कापसासाठी",
            "cotton"
        ],

        "सोयाबीन": [
            "सोयाबीन","सोयाबिन","सोयाबीनची","सोयाबीनला",
            "soybean","soyabean","soy"
        ],

        "हरभरा": [
            "हरभरा","हरभऱ","हरभऱ्याचा","हरभऱ्याची","हरभऱ्याला",
            "chickpea","gram","चना"
        ],

        "तांदूळ": [
            "तांदूळ","तांदळ","तांदळाचा","तांदळाची","तांदळाला",
            "rice","धान"
        ],

        "मका": [
            "मका","मक्य","मक्याचा","मक्याची","मक्याला",
            "maize","corn"
        ],

        "कांदा": [
            "कांदा","कांद्य","कांद्याचा","कांद्याची","कांद्याला",
            "onion"
        ],

        "टोमॅटो": [
            "टोमॅटो","टोमॅटोचा","टोमॅटोची","टोमॅटोला",
            "tomato"
        ],

        "बटाटा": [
            "बटाटा","बटाट","बटाट्याचा","बटाट्याची","बटाट्याला",
            "potato"
        ]
    }

    # -------------------------
    # Topic Keywords
    # -------------------------

    topics = {

        "season":[
            "हंगाम",
            "सीझन",
            "season"
        ],

        "sowing":[
            "पेरणी",
            "लागवड",
            "कधी",
            "महिना",
            "पेरावे",
            "लावावे",
            "sowing",
            "plant",
            "planting"
        ],

        "fertilizer":[
            "खत",
            "युरिया",
            "डीएपी",
            "dap",
            "npk",
            "एनपीके",
            "fertilizer",
            "fertiliser",
            "urea"
        ],

        "irrigation":[
            "सिंचन",
            "पाणी",
            "पाणी द्यावे",
            "पाणी किती",
            "water",
            "watering",
            "irrigation"
        ],

        "disease":[
            "रोग",
            "कीड",
            "आजार",
            "disease",
            "pest"
        ],

        "solution":[
            "उपाय",
            "नियंत्रण",
            "औषध",
            "फवारणी",
            "medicine",
            "spray",
            "solution"
        ]
    }

    crop = None
    topic = None

    # -------------------------
    # Crop Detection
    # -------------------------

    for crop_name, keywords in crops.items():
        if any(word in question for word in keywords):
            crop = crop_name
            break

    # -------------------------
    # Topic Detection
    # -------------------------

    for topic_name, keywords in topics.items():
        if any(word in question for word in keywords):
            topic = topic_name
            break

    print("=" * 50)
    print("Question :", question)
    print("Crop     :", crop)
    print("Topic    :", topic)
    print("=" * 50)

    return crop, topic