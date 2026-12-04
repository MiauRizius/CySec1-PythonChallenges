import json
import collections


def login_log(jsonified_log: str) -> dict[str, list]:
    j = json.loads(jsonified_log)
    count = collections.defaultdict(list)
    for e in j:
        if not e["success"]:
            count[e["username"]].append(e["ip"])
    count = {k: sorted(v) for k, v in count.items() if len(v) >= 5}
    return dict(count)


def main() -> None:
    # Note for people looking over this exercise: Only this test things are AI generated
    # because I wanted something I can test the program with. Everything else is selfmade, i promise :D

    # Test 1: Genau fünf fehlgeschlagene Loginversuche
    data = [
        {"username": "alice", "ip": "192.168.1.5", "source": "web", "success": False, "timestamp": 1},
        {"username": "alice", "ip": "192.168.1.2", "source": "web", "success": False, "timestamp": 2},
        {"username": "alice", "ip": "10.0.0.1", "source": "web", "success": False, "timestamp": 3},
        {"username": "alice", "ip": "172.16.0.1", "source": "web", "success": False, "timestamp": 4},
        {"username": "alice", "ip": "192.168.1.3", "source": "web", "success": False, "timestamp": 5},
    ]

    assert login_log(json.dumps(data)) == {
        "alice": ["10.0.0.1", "172.16.0.1", "192.168.1.2", "192.168.1.3", "192.168.1.5"]
    }

    # Test 2: Weniger als fünf Fehlversuche -> Benutzer wird ignoriert
    data = [
        {"username": "bob", "ip": "10.0.0.1", "source": "web", "success": False, "timestamp": 1},
        {"username": "bob", "ip": "10.0.0.2", "source": "web", "success": False, "timestamp": 2},
        {"username": "bob", "ip": "10.0.0.3", "source": "web", "success": False, "timestamp": 3},
        {"username": "bob", "ip": "10.0.0.4", "source": "web", "success": False, "timestamp": 4},
    ]

    assert login_log(json.dumps(data)) == {}

    # Test 3: Erfolgreiche Logins zählen nicht
    data = [
        {"username": "alice", "ip": "10.0.0.1", "source": "web", "success": False, "timestamp": 1},
        {"username": "alice", "ip": "10.0.0.2", "source": "web", "success": False, "timestamp": 2},
        {"username": "alice", "ip": "10.0.0.3", "source": "web", "success": False, "timestamp": 3},
        {"username": "alice", "ip": "10.0.0.4", "source": "web", "success": False, "timestamp": 4},
        {"username": "alice", "ip": "10.0.0.5", "source": "web", "success": True, "timestamp": 5},
    ]

    assert login_log(json.dumps(data)) == {}

    # Test 4: Mehrere Benutzer mit unterschiedlichen Fehlversuchen
    data = [
        {"username": "alice", "ip": "10.0.0.1", "source": "web", "success": False, "timestamp": 1},
        {"username": "alice", "ip": "10.0.0.2", "source": "web", "success": False, "timestamp": 2},
        {"username": "alice", "ip": "10.0.0.3", "source": "web", "success": False, "timestamp": 3},
        {"username": "alice", "ip": "10.0.0.4", "source": "web", "success": False, "timestamp": 4},
        {"username": "alice", "ip": "10.0.0.5", "source": "web", "success": False, "timestamp": 5},
        {"username": "bob", "ip": "192.168.0.1", "source": "web", "success": False, "timestamp": 6},
        {"username": "bob", "ip": "192.168.0.2", "source": "web", "success": False, "timestamp": 7},
        {"username": "bob", "ip": "192.168.0.3", "source": "web", "success": False, "timestamp": 8},
        {"username": "bob", "ip": "192.168.0.4", "source": "web", "success": False, "timestamp": 9},
        {"username": "bob", "ip": "192.168.0.5", "source": "web", "success": False, "timestamp": 10},
        {"username": "charlie", "ip": "127.0.0.1", "source": "web", "success": False, "timestamp": 11},
    ]

    assert login_log(json.dumps(data)) == {
        "alice": ["10.0.0.1", "10.0.0.2", "10.0.0.3", "10.0.0.4", "10.0.0.5"],
        "bob": ["192.168.0.1", "192.168.0.2", "192.168.0.3", "192.168.0.4", "192.168.0.5"]
    }

    # Test 5: Leere Eingabe
    assert login_log("[]") == {}

    print("All tests passed!")



if __name__ == '__main__':
    main()
