def extract_keywords(question):

    question = question.strip().lower()

    # Crop Keywords
    crops = {
        "गहू": ["गहू", "गव्ह", "गव्हासाठी", "गव्हाची", "गव्हाला"],
        "ऊस": ["ऊस", "उस", "उसाची", "उसासाठी", "उसाला"],
        "कापूस": ["कापूस", "कापसा", "कापसाची", "कापसाला", "कापसासाठी"],
        "तांदूळ": ["तांदूळ", "तांदळ", "तांदळाची", "तांदळाला"],
        "सोयाबीन": ["सोयाबीन", "सोयाबिन", "सोयाबीनची", "सोयाबीनसाठी"],
        "हरभरा": ["हरभरा", "हरभऱ", "हरभऱ्याची", "हरभऱ्याला"],
        "मका": ["मका", "मक्य", "मक्याची", "मक्यासाठी"],
        "कांदा": ["कांदा", "कांद्य", "कांद्याची", "कांद्याला"],
        "टोमॅटो": ["टोमॅटो", "टोमॅटोची", "टोमॅटोला"],
        "बटाटा": ["बटाटा", "बटाट", "बटाट्याची", "बटाट्याला"]
    }

    # Topic Keywords
    topics = {
        "season": [
            "हंगाम",
            "सीझन",
            "season"
        ],

        "sowing": [
            "पेरणी",
            "लागवड",
            "कधी",
            "महिना",
            "पेरावे",
            "लावावे"
        ],

        "fertilizer": [
            "खत",
            "युरिया",
            "dap",
            "डीएपी",
            "एनपीके"
        ],

        "irrigation": [
            "पाणी",
            "सिंचन",
            "पाणी द्यावे",
            "पाणी किती"
        ],

        "disease": [
            "रोग",
            "कीड",
            "आजार"
        ],

        "solution": [
            "उपाय",
            "नियंत्रण",
            "औषध",
            "फवारणी"
        ]
    }

    crop = None
    topic = None

    # Crop Search
    for crop_name, keywords in crops.items():
        for word in keywords:
            if word in question:
                crop = crop_name
                break
        if crop:
            break

    # Topic Search
    for topic_name, keywords in topics.items():
        for word in keywords:
            if word in question:
                topic = topic_name
                break
        if topic:
            break

    print("Question :", question)
    print("Crop     :", crop)
    print("Topic    :", topic)

    return crop, topic