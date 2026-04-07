import hashlib
from typing import Dict

# User database
USERS = {
    "alice@example.com": {
        "password": hashlib.sha256("secure123".encode()).hexdigest(),
        "name": "Alice Johnson"
    },
    "bob@example.com": {
        "password": hashlib.sha256("pass456".encode()).hexdigest(),
        "name": "Bob Smith"
    }
}

# Gift card database
GIFT_CARDS = {
    "G1FT23": {"balance": 50.00, "valid": True, "owner": "alice@example.com"},
    "C0D3X9": {"balance": 25.00, "valid": True, "owner": "bob@example.com"},
    "B0NU5Z": {"balance": 100.00, "valid": True, "owner": "alice@example.com"},
    "S4L3S7": {"balance": 10.00, "valid": False, "owner": "alice@example.com"},
    "FR33D4": {"balance": 75.00, "valid": True, "owner": "charlie@example.com"}
}

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()

def verify_login(email: str, password: str) -> bool:
    if email not in USERS:
        return False
    return USERS[email]["password"] == hash_password(password)

def validate_gift_card(code: str, user_email: str) -> Dict:
    code = code.upper().strip()
    
    if code not in GIFT_CARDS:
        return {"valid": False, "reason": "Code not found"}
    
    card = GIFT_CARDS[code]
    
    if not card.get("valid", False):
        return {"valid": False, "reason": "Card expired or invalid"}
    
    if card.get("owner") != user_email:
        return {"valid": False, "reason": "Card belongs to another user"}
    
    return {"valid": True, "balance": card["balance"], "code": code}

def get_user_name(email: str) -> str:
    return USERS.get(email, {}).get("name", email.split('@')[0])