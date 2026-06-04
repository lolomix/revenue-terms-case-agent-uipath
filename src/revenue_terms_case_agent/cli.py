from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .case_workflow import run_case, to_json


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the local Revenue Terms Case Agent demo.")
    parser.add_argument("contract", type=Path, help="Path to a redacted contract text file.")
    parser.add_argument("--customer", default="Redacted Customer")
    parser.add_argument("--contract-type", default="SOW")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if not args.contract.exists():
        print(f"contract not found: {args.contract}", file=sys.stderr)
        return 2

    case = run_case(
        args.contract.read_text(encoding="utf-8"),
        customer_name=args.customer,
        contract_type=args.contract_type,
    )
    payload = to_json(case)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload + "\n", encoding="utf-8")
    print(f"case_id={case.case_id}")
    print(f"risk_score={case.risk_score}")
    print(f"route={case.route}")
    print(f"review_tasks={len(case.review_tasks)}")
    if not args.output:
        print(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
