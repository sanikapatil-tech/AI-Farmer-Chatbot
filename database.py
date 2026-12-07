import sqlite3

DATABASE = "data/farmer_chat.db"


def get_connection():
    return sqlite3.connect(DATABASE)


def create_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Chat History Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL,
        language TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Crop Information Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS crop_information (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        crop_name TEXT NOT NULL,
        season TEXT,
        sowing_time TEXT,
        fertilizer TEXT,
        irrigation TEXT,
        disease TEXT,
        solution TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_chat(question, answer, language):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO chat_history(question, answer, language)
    VALUES (?, ?, ?)
    """, (question, answer, language))

    conn.commit()
    conn.close()


def get_all_chats():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, question, answer, language, created_at
    FROM chat_history
    ORDER BY id DESC
    """)

    chats = cursor.fetchall()

    conn.close()
    return chats


def get_chat_by_id(chat_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, question, answer, language, created_at
    FROM chat_history
    WHERE id = ?
    """, (chat_id,))

    chat = cursor.fetchone()

    conn.close()
    return chat


def insert_sample_data():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM crop_information")

    data = [

        ("गहू","रब्बी","ऑक्टोबर ते नोव्हेंबर","DAP व युरिया","15-20 दिवसांनी","करपा रोग","योग्य बुरशीनाशकाची फवारणी करा"),

        ("ऊस","वार्षिक","जानेवारी ते मार्च","सेंद्रिय खत व युरिया","7-10 दिवसांनी","लाल कुज","संक्रमित झाडे काढून टाका"),

        ("कापूस","खरीप","मे ते जून","DAP व पोटॅश","गरजेनुसार","बोंडअळी","शिफारस केलेले कीटकनाशक वापरा"),

        ("सोयाबीन","खरीप","जून ते जुलै","DAP","10-15 दिवसांनी","तांबेरा","योग्य बुरशीनाशक फवारणी करा"),

        ("हरभरा","रब्बी","ऑक्टोबर","SSP","15 दिवसांनी","मर रोग","बीज प्रक्रिया करा"),

        ("तांदूळ","खरीप","जून ते जुलै","युरिया","सतत ओलावा ठेवा","करपा","बुरशीनाशक फवारणी करा"),

        ("मका","खरीप","जून","NPK","10 दिवसांनी","करपा","योग्य औषध फवारणी करा"),

        ("कांदा","रब्बी","ऑक्टोबर ते डिसेंबर","युरिया","7 दिवसांनी","जांभळा डाग","बुरशीनाशक फवारणी करा"),

        ("टोमॅटो","रब्बी","सप्टेंबर ते ऑक्टोबर","सेंद्रिय खत","5-7 दिवसांनी","अगेती करपा","कॉपरयुक्त बुरशीनाशक वापरा"),

        ("बटाटा","रब्बी","ऑक्टोबर","NPK","7 दिवसांनी","ब्लाइट","योग्य बुरशीनाशक वापरा")

    ]

    cursor.executemany("""
    INSERT INTO crop_information
    (
        crop_name,
        season,
        sowing_time,
        fertilizer,
        irrigation,
        disease,
        solution
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()