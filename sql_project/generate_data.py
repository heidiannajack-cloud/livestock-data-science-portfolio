import sqlite3
import random
from datetime import date, timedelta

random.seed(42)

conn = sqlite3.connect("herd.db")

for table in ["weight_records", "health_events", "milk_records", "animals"]:
    conn.execute(f"DELETE FROM {table};")

BREEDS = ["Holstein", "Jersey", "Brown Swiss", "Ayrshire"]
today = date.today()

# ---- animals ----
animals = []
for animal_id in range(1, 61):
    breed = random.choice(BREEDS)
    sex = "F" if random.random() < 0.85 else "M"
    age_days = random.randint(200, 2200)
    birth_date = today - timedelta(days=age_days)
    animals.append((animal_id, f"TT-{animal_id:04d}", breed, sex, birth_date.isoformat(), None, None))

conn.executemany(
    "INSERT INTO animals (animal_id, tag_number, breed, sex, birth_date, dam_id, sire_id) VALUES (?,?,?,?,?,?,?)",
    animals
)

# ---- milk records ----
milk_rows, record_id = [], 1
for animal_id, tag, breed, sex, birth_date, dam, sire in animals:
    if sex != "F":
        continue
    birth = date.fromisoformat(birth_date)
    if (today - birth).days < 640:
        continue
    baseline = random.uniform(22, 34)
    for days_ago in range(120, 0, -3):
        record_date = today - timedelta(days=days_ago)
        yield_liters = round(max(0, baseline + random.gauss(0, 2.5)), 1)
        scc = random.choice([random.randint(50, 200)] * 9 + [random.randint(400, 900)])
        milk_rows.append((record_id, animal_id, record_date.isoformat(), yield_liters,
                           round(random.uniform(3.2, 4.8), 2), round(random.uniform(3.0, 3.6), 2), scc))
        record_id += 1

conn.executemany(
    "INSERT INTO milk_records (record_id, animal_id, record_date, yield_liters, fat_pct, protein_pct, scc) VALUES (?,?,?,?,?,?,?)",
    milk_rows
)

# ---- health events ----
event_types = ["mastitis", "lameness", "respiratory", "calving", "routine_checkup"]
health_rows, event_id = [], 1
for animal_id, tag, breed, sex, birth_date, dam, sire in animals:
    for _ in range(random.choice([0, 0, 0, 1, 1, 2])):
        event_date = today - timedelta(days=random.randint(1, 150))
        etype = random.choice(event_types)
        treatment = "antibiotics" if etype in ("mastitis", "respiratory") else ("hoof trim" if etype == "lameness" else None)
        health_rows.append((event_id, animal_id, event_date.isoformat(), etype, treatment))
        event_id += 1

conn.executemany(
    "INSERT INTO health_events (event_id, animal_id, event_date, event_type, treatment) VALUES (?,?,?,?,?)",
    health_rows
)

# ---- weight records ----
weight_rows, wrecord_id = [], 1
for animal_id, tag, breed, sex, birth_date, dam, sire in animals:
    birth = date.fromisoformat(birth_date)
    base_weight = random.uniform(35, 45)
    for days_ago in range(360, 0, -30):
        w_date = today - timedelta(days=days_ago)
        if w_date < birth:
            continue
        age_at_record = (w_date - birth).days
        weight_kg = round(min(650, base_weight + age_at_record * random.uniform(0.55, 0.75)), 1)
        weight_rows.append((wrecord_id, animal_id, w_date.isoformat(), weight_kg))
        wrecord_id += 1

conn.executemany(
    "INSERT INTO weight_records (record_id, animal_id, record_date, weight_kg) VALUES (?,?,?,?)",
    weight_rows
)

conn.commit()

for table in ["animals", "milk_records", "health_events", "weight_records"]:
    n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(f"{table}: {n} rows")

conn.close()