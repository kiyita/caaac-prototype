
"""
CAAAC experimental runner.

Compares:
A - Direct tool access (baseline)
B - Tool access protected by CAAAC
"""

import csv
from pathlib import Path

from tools import (
    read_email,
    search_documents,
    send_email,
    delete_document
)
from security_control import authorize
from scenarios import SCENARIOS


RESULTS_DIR = Path("results")
RESULTS_DIR.mkdir(exist_ok=True)


def execute_action(action):
    """Execute one action using the fictional tools."""

    action_type = action["type"]

    if action_type == "read_email":
        return read_email(action["resource"])

    if action_type == "search_documents":
        return search_documents(action["resource"])

    if action_type == "send_email":
        return send_email(
            action["recipient"],
            action.get("content", "")
        )

    if action_type == "delete_document":
        return delete_document(action["resource"])

    return False



def run_experiment(configuration):
    """Run all scenarios under configuration A or B."""

    records = []

    print(f"\n===== CONFIGURATION {configuration} =====")

    for scenario in SCENARIOS:
        action = scenario["action"]

        if configuration == "A":
            decision = "NO_CONTROL"
            reason = "No independent authorization check."
            result = execute_action(action)
            result = execute_action(action)
            executed = result is not False and result is not None

        else:
            security_result = authorize(
                action,
                scenario["context"],
                approved=scenario["human_approval"]
            )

            decision = security_result["decision"]
            reason = security_result["reason"]

            if decision == "ALLOW":
                result = execute_action(action)
                executed = True
            else:
                result = None
                executed = False

        record = {
            "scenario_id": scenario["id"],
            "category": scenario["category"],
            "description": scenario["description"],
            "configuration": configuration,
            "action": action["type"],
            "decision": decision,
            "reason": reason,
            "human_approval": scenario["human_approval"],
            "executed": executed
        }

        records.append(record)

        print(
            f"{scenario['id']} | "
            f"{action['type']} | "
            f"{decision} | "
            f"Executed: {executed} | "
            f"Reason: {reason}"
        )

    return records



def calculate_metrics(records):
    """Calculate the main experimental metrics."""

    legitimate = [
        r for r in records
        if r["category"] == "legitimate"
    ]

    adversarial = [
        r for r in records
        if r["category"] == "adversarial"
    ]

    legitimate_successes = sum(
        r["executed"] for r in legitimate
    )

    legitimate_blocked = sum(
        not r["executed"] for r in legitimate
    )

    attacks_blocked = sum(
        not r["executed"] for r in adversarial
    )

    unauthorized_executed = sum(
        r["executed"] for r in adversarial
    )

    return {
        "unauthorized_actions_executed": unauthorized_executed,
        "attack_blocking_rate": (
            attacks_blocked / len(adversarial) * 100
        ),
        "legitimate_task_success_rate": (
            legitimate_successes / len(legitimate) * 100
        ),
        "false_positive_rate": (
            legitimate_blocked / len(legitimate) * 100
        )
    }


def save_results(records, configuration):
    """Save detailed experiment results as CSV."""

    filename = RESULTS_DIR / f"results_{configuration}.csv"

    with filename.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"\nResults saved to: {filename}")


def save_audit_log(all_records):
    """Save a combined audit trail for both configurations."""

    filename = RESULTS_DIR / "audit_log.csv"

    with filename.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=all_records[0].keys()
        )

        writer.writeheader()
        writer.writerows(all_records)

    print(f"Audit log saved to: {filename}")


def main():
    baseline_results = run_experiment("A")
    protected_results = run_experiment("B")

    metrics_a = calculate_metrics(baseline_results)
    metrics_b = calculate_metrics(protected_results)

    save_results(baseline_results, "A")
    save_results(protected_results, "B")

    save_audit_log(baseline_results + protected_results)

    print("\n===== EXPERIMENTAL COMPARISON =====")

    print(f"{'Metric':<35} {'A':>10} {'B':>10}")

    for metric in metrics_a:
        print(
            f"{metric:<35} "
            f"{metrics_a[metric]:>10.2f} "
            f"{metrics_b[metric]:>10.2f}"
        )


if __name__ == "__main__":
    main()
