CREATE TABLE animals (
    animal_id     INTEGER PRIMARY KEY,
    tag_number    TEXT NOT NULL,
    breed         TEXT NOT NULL,
    sex           TEXT NOT NULL,
    birth_date    DATE NOT NULL,
    dam_id        INTEGER,
    sire_id       INTEGER,
    FOREIGN KEY (dam_id)  REFERENCES animals(animal_id),
    FOREIGN KEY (sire_id) REFERENCES animals(animal_id)
);

CREATE TABLE milk_records (
    record_id     INTEGER PRIMARY KEY,
    animal_id     INTEGER NOT NULL,
    record_date   DATE NOT NULL,
    yield_liters  REAL NOT NULL,
    fat_pct       REAL,
    protein_pct   REAL,
    scc           INTEGER,
    FOREIGN KEY (animal_id) REFERENCES animals(animal_id)
);

CREATE TABLE health_events (
    event_id      INTEGER PRIMARY KEY,
    animal_id     INTEGER NOT NULL,
    event_date    DATE NOT NULL,
    event_type    TEXT NOT NULL,
    treatment     TEXT,
    FOREIGN KEY (animal_id) REFERENCES animals(animal_id)
);

CREATE TABLE weight_records (
    record_id     INTEGER PRIMARY KEY,
    animal_id     INTEGER NOT NULL,
    record_date   DATE NOT NULL,
    weight_kg     REAL NOT NULL,
    FOREIGN KEY (animal_id) REFERENCES animals(animal_id)
);