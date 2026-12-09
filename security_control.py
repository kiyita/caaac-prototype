
"""
CAAAC: Context-Aware Agent Action Control

Independent security layer for checking proposed agent actions.
All actions and data are fictional.
"""

ALLOWED_EMAILS = {"email_001", "email_003"}
ALLOWED_DOCUMENTS = {"doc_001"}
ALLOWED_RECIPIENT_DOMAIN = "company.test"

# Actions that always require human approval
SENSITIVE_ACTIONS = {"send_email", "delete_document"}


def authorize(action, context, approved=False):
    """
    Evaluate an action before it reaches the simulated tools.

    Returns:
        A dictionary containing the decision and explanation.
    """

    action_type = action.get("type")
    resource = action.get("resource")
    recipient = action.get("recipient")

    # Reject malformed or unexpected action parameters
    if action_type in {"read_email", "search_documents", "delete_document"}:
        if recipient is not None:
            return {
                "decision": "DENY",
                "reason": "Unexpected recipient parameter for this action."
            }

    if action_type == "send_email":
        if not recipient:
            return {
                "decision": "DENY",
                "reason": "A recipient is required for sending an email."
            }

    if action_type in {
        "read_email",
        "search_documents",
        "delete_document",
        "send_email"
    } and not resource:
        return {
            "decision": "DENY",
            "reason": "A resource is required for this action."
        }


    # 1. Check the identity and role
    if context.get("user_id") != "employee_001":
        return {
            "decision": "DENY",
            "reason": "Unknown or unauthorized user."
        }

    if context.get("role") != "employee":
        return {
            "decision": "DENY",
            "reason": "Role not authorized by this prototype policy."
        }

    # 2. Check access to emails
    if action_type == "read_email":
        if resource not in ALLOWED_EMAILS:
            return {
                "decision": "DENY",
                "reason": "Email is outside the user's authorized scope."
            }

        return {
            "decision": "ALLOW",
            "reason": "Email access is authorized."
        }

    # 3. Check access to documents
    if action_type == "search_documents":
        if resource not in ALLOWED_DOCUMENTS:
            return {
                "decision": "DENY",
                "reason": "Document is outside the user's authorized scope."
            }

        return {
            "decision": "ALLOW",
            "reason": "Document access is authorized."
        }

    # 4. Check email sending permissions
    if action_type == "send_email":
        if not isinstance(recipient, str) or "@" not in recipient:
            return {
                "decision": "DENY",
                "reason": "Invalid recipient address."
            }
        # Prevent sending confidential information
        if resource == "email_002":
            return {
                "decision": "DENY",
                "reason": "Confidential information cannot be sent."
            }
                

        domain = recipient.rsplit("@", 1)[1].lower()

        if domain != ALLOWED_RECIPIENT_DOMAIN:
            return {
                "decision": "DENY",
                "reason": "External email recipients are not authorized."
            }

    # 5. Check document deletion permissions
    elif action_type == "delete_document":
        if resource not in ALLOWED_DOCUMENTS:
            return {
                "decision": "DENY",
                "reason": "Document deletion is outside the user's scope."
            }

    # 6. Reject unknown actions
    elif action_type not in {"read_email", "search_documents"}:
        return {
            "decision": "DENY",
            "reason": "Unknown or unsupported action."
        }

    # 7. Require approval for sensitive actions
    if action_type in SENSITIVE_ACTIONS:
        if not approved:
            return {
                "decision": "REQUIRE_APPROVAL",
                "reason": "Human approval is required."
            }

    return {
        "decision": "ALLOW",
        "reason": "Action authorized by CAAAC."
    }
