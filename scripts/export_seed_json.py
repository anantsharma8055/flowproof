"""Write the shared seed data as JSON so the Graftcode service uses exactly the data the ground-truth checks use."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services"))
from seed import ASSETS, EMPLOYEES, TICKETS
(ROOT / "graftcode" / "data.json").write_text(json.dumps({"employees": EMPLOYEES, "assets": ASSETS, "tickets": TICKETS}))
print("tickets", len(TICKETS), "assets", len(ASSETS), "employees", len(EMPLOYEES))
