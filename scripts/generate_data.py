import pandas as pd
import random
from datetime import datetime, timedelta

# ---------- PROVIDERS ----------
providers = []
specialties = ["Medical Oncology","Radiation Oncology","Surgical Oncology"]
cities = ["New York","Chicago","Houston","Boston","Seattle"]

for i in range(1,501):
    providers.append([
        f"PR{i:03}",
        f"Dr_{i}",
        random.choice(specialties),
        f"Cancer Hospital {random.randint(1,50)}",
        random.choice(cities)
    ])

providers_df = pd.DataFrame(providers,
columns=["provider_id","provider_name","specialty","hospital","city"])

providers_df.to_csv("data/providers.csv",index=False)


# ---------- ENCOUNTERS ----------
encounters=[]
visit_types=["Consultation","Follow-up","Emergency"]

for i in range(1,120001):
    encounters.append([
        f"ENC{i:06}",
        f"P{random.randint(1,50000):05}",
        f"PR{random.randint(1,500):03}",
        datetime(2023,1,1)+timedelta(days=random.randint(0,700)),
        random.choice(visit_types)
    ])

encounters_df=pd.DataFrame(encounters,
columns=["encounter_id","patient_id","provider_id","visit_date","visit_type"])

encounters_df.to_csv("data/encounters.csv",index=False)


# ---------- TREATMENTS ----------
treatments=[]
types=["Chemotherapy","Radiation","Surgery","Immunotherapy"]

for i in range(1,120001):
    treatments.append([
        f"T{i:06}",
        f"ENC{i:06}",
        random.choice(["Lung","Breast","Colon","Prostate"]),
        random.choice(types),
        random.randint(5000,50000)
    ])

treatments_df=pd.DataFrame(treatments,
columns=["treatment_id","encounter_id","cancer_type","treatment_type","treatment_cost"])

treatments_df.to_csv("data/treatments.csv",index=False)


# ---------- BILLING ----------
billing=[]

insurance=["Aetna","Cigna","BlueCross","UnitedHealth"]

for i in range(1,120001):
    billed=random.randint(8000,60000)
    paid=int(billed*random.uniform(0.6,0.95))

    billing.append([
        f"B{i:06}",
        f"ENC{i:06}",
        random.choice(insurance),
        billed,
        paid
    ])

billing_df=pd.DataFrame(billing,
columns=["bill_id","encounter_id","insurance_provider","billed_amount","paid_amount"])

billing_df.to_csv("data/billing.csv",index=False)

print("Data generation completed.")