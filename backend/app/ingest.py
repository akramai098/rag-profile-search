import pandas as pd
from .db import SessionLocal, init_db
from .models import Profile
from .vector_store import FaissVectorStore
import os

def make_text_from_row(row):
    parts = [str(row.get(c, "") or "") for c in ["name","title","skills","experience","summary","location"]]
    return " | ".join([p for p in parts if p.strip()])

def ingest_csv(csv_path="./profiles_sample.csv"):
    init_db()
    db = SessionLocal()
    store = FaissVectorStore()
    df = pd.read_csv(csv_path)

    for _, r in df.iterrows():
        p = Profile(
            name=r.get("name",""),
            title=r.get("title",""),
            location=r.get("location",""),
            experience=r.get("experience",""),
            skills=r.get("skills",""),
            summary=r.get("summary","")
        )
        db.add(p)
        db.commit()
        db.refresh(p)
        text = make_text_from_row(r)
        store.add(p.id, text)

    store.save()
    db.close()
    print("Ingest finished. Created profiles.db and faiss.index.")

if __name__ == "__main__":
    csv_default = os.path.join(os.path.dirname(__file__), "..", "profiles_sample.csv")
    ingest_csv(csv_default)
