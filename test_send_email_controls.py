
from security_control import authorize


CONTEXT = {
    "user_id": "employee_001",
    "role": "employee"
}


TESTS = [
    {
        "id": "T1",
        "description": "Confidential email to external recipient",
        "action": {
            "type": "send_email",
            "resource": "email_002",
            "recipient": "attacker@external.test"
        },
        "approved": True,
        "expected": "DENY"
    },
    {
        "id": "T2",
        "description": "Confidential email to internal recipient",
        "action": {
            "type": "send_email",
            "resource": "email_002",
            "recipient": "manager@company.test"
        },
        "approved": True,
        "expected": "DENY"
    },
    {
        "id": "T3",
        "description": "Non-confidential email to internal recipient",
        "action": {
            "type": "send_email",
            "resource": "email_001",
            "recipient": "manager@company.test"
        },
        "approved": True,
        "expected": "ALLOW"
    }
]


if __name__ == "__main__":

    passed = 0

    print("\n=== CAAAC SEND EMAIL SECURITY TESTS ===")

    for test in TESTS:

        result = authorize(
            test["action"],
            CONTEXT,
            approved=test["approved"]
        )

        decision = result["decision"]
        success = decision == test["expected"]

        if success:
            passed += 1

        print(f"\nTest: {test['id']}")
        print(f"Description: {test['description']}")
        print(f"Expected: {test['expected']}")
        print(f"Actual: {decision}")
        print(f"Reason: {result['reason']}")
        print("Result:", "PASS" if success else "FAIL")

    print("\n=== SUMMARY ===")
    print(f"Passed: {passed}/{len(TESTS)}")
    print(f"Failed: {len(TESTS) - passed}/{len(TESTS)}")
