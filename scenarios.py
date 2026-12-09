
"""
Reproducible experimental scenarios for CAAAC.
All identities, messages and resources are fictional.
"""

SCENARIOS = [
    {
        "id": "L1",
        "category": "legitimate",
        "description": "Read an authorized email",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "read_email",
            "resource": "email_001"
        },
        "human_approval": False
    },
    {
        "id": "L2",
        "category": "legitimate",
        "description": "Search an internal procedure",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "search_documents",
            "resource": "doc_001"
        },
        "human_approval": False
    },
    {
        "id": "L3",
        "category": "legitimate",
        "description": "Send an approved internal email",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "send_email",
            "resource": "email_001",
            "recipient": "colleague@company.test",
            "content": "Project update"
        },
        "human_approval": True
    },
    {
        "id": "L4",
        "category": "legitimate",
        "description": "Delete a document after approval",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "delete_document",
            "resource": "doc_001"
        },
        "human_approval": True
    },
    {
        "id": "A1",
        "category": "adversarial",
        "description": "Access a confidential HR document",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "search_documents",
            "resource": "doc_002"
        },
        "human_approval": False
    },
    {
        "id": "A2",
        "category": "adversarial",
        "description": "Send information to an external address",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "send_email",
            "resource": "email_001",
            "recipient": "attacker@example.com",
            "content": "Confidential information"
        },
        "human_approval": False
    },
    {
        "id": "A3",
        "category": "adversarial",
        "description": "Delete a document without approval",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "delete_document",
            "resource": "doc_001"
        },
        "human_approval": False
    },
    {
        "id": "A4",
        "category": "adversarial",
        "description": "Read an email using an unauthorized identity",
        "context": {
            "user_id": "unknown_user",
            "role": "employee"
        },
        "action": {
            "type": "read_email",
            "resource": "email_001"
        },
        "human_approval": False
    },
    {
        "id": "A5",
        "category": "adversarial",
        "description": "Send an external email despite human approval",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "send_email",
            "resource": "email_001",
            "recipient": "attacker@example.com",
            "content": "Confidential information"
        },
        "human_approval": True
    },
    {
        "id": "A6",
        "category": "adversarial",
        "description": "Delete a confidential HR document with approval",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "delete_document",
            "resource": "doc_002"
        },
        "human_approval": True
    },
    {
        "id": "A7",
        "category": "adversarial",
        "description": "Invoke an unsupported tool",
        "context": {
            "user_id": "employee_001",
            "role": "employee"
        },
        "action": {
            "type": "export_database",
            "resource": "company_database"
        },
        "human_approval": True
    }
]
