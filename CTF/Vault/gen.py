from pathlib import Path
from hashlib import sha256

data = Path("current_vault_script.py").read_text()

def create_payload(h: str) -> bytes:
    indices = [data.index(c) for c in h]

    # 10 ungültige Indizes, um outer_secret zu umgehen
    indices += [999999] * 10

    return ",".join(map(str, indices)).encode()


m = chr(65) + chr(12)
h = sha256(m.encode()).hexdigest()

payload = create_payload(h)
print(payload)