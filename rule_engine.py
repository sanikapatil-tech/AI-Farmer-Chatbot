from database import get_connection


def get_rule_based_response(crop, topic):

    if crop is None or topic is None:
        print("Crop किंवा Topic मिळाला नाही")
        return None

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            season,
            sowing_time,
            fertilizer,
            irrigation,
            disease,
            solution
        FROM crop_information
        WHERE crop_name = ?
    """, (crop,))

    data = cursor.fetchone()

    print("Crop :", crop)
    print("Topic :", topic)
    print("Database Data :", data)

    conn.close()

    if data is None:
        return None

    season, sowing, fertilizer, irrigation, disease, solution = data

    if topic == "season":
        return f"{crop} हे {season} हंगामातील पीक आहे."

    elif topic == "sowing":
        return f"{crop} ची पेरणी {sowing} दरम्यान करावी."

    elif topic == "fertilizer":
        return f"{crop} साठी {fertilizer} वापरावे."

    elif topic == "irrigation":
        return f"{crop} ला {irrigation} पाणी द्यावे."

    elif topic == "disease":
        return f"{crop} मध्ये सामान्यतः {disease} आढळतो."

    elif topic == "solution":
        return f"{crop} साठी उपाय : {solution}"

    return None