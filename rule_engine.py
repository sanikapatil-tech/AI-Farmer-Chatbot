from database import get_connection


def get_rule_based_response(crop, topic):

    # जर crop सापडला नाही तर उत्तर नाही
    if crop is None:
        print("Crop मिळाला नाही")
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

    conn.close()

    print("Crop :", crop)
    print("Topic :", topic)
    print("Database Data :", data)

    if data is None:
        return None

    season, sowing, fertilizer, irrigation, disease, solution = data

    # -----------------------------
    # जर Topic मिळाला नाही
    # पूर्ण माहिती दाखवा
    # -----------------------------
    if topic is None:

        return f"""
🌾 {crop}

🌱 हंगाम : {season}

📅 पेरणी :
{sowing}

🌿 खत :
{fertilizer}

💧 सिंचन :
{irrigation}

🦠 रोग :
{disease}

💊 उपाय :
{solution}
"""

    # -----------------------------
    # Season
    # -----------------------------
    elif topic == "season":
        return f"🌱 {crop} हे {season} हंगामातील पीक आहे."

    # -----------------------------
    # Sowing
    # -----------------------------
    elif topic == "sowing":
        return f"📅 {crop} ची पेरणी {sowing} दरम्यान करावी."

    # -----------------------------
    # Fertilizer
    # -----------------------------
    elif topic == "fertilizer":
        return f"🌿 {crop} साठी {fertilizer} वापरावे."

    # -----------------------------
    # Irrigation
    # -----------------------------
    elif topic == "irrigation":
        return f"💧 {crop} ला {irrigation} पाणी द्यावे."

    # -----------------------------
    # Disease
    # -----------------------------
    elif topic == "disease":
        return f"🦠 {crop} मध्ये सामान्यतः {disease} रोग आढळतो."

    # -----------------------------
    # Solution
    # -----------------------------
    elif topic == "solution":
        return f"💊 {crop} साठी उपाय : {solution}"

    return None