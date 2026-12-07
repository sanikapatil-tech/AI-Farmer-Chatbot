import sqlite3

DATABASE = "data/farmer_chat.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

# जुना डेटा Delete
cursor.execute("DELETE FROM crop_information")

crop_data = [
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

records = []

# प्रत्येक पिकासाठी 50 Records
for crop in crop_data:
    for i in range(50):
        records.append(crop)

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
""", records)

conn.commit()

cursor.execute("SELECT COUNT(*) FROM crop_information")
count = cursor.fetchone()[0]

print(f"✅ Total Records Inserted: {count}")

conn.close()