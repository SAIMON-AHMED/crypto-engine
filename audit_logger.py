import os
from datetime import datetime

def log_event(event_type: str, details: str, duration_ms: float | None=None):
    os.makedirs('logs', exist_ok=True)
    filename = os.path.join('logs', 'audit.log')

    dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    
    with open(filename, "a", encoding='utf-8') as f:
        f.write(f"[{dt}] [{event_type}] {details}")
        if duration_ms is not None:
            f.write(f" ({duration_ms:.2f} ms) \n")
        else:
            f.write("\n")


                    
