import json
import math
import sys
from datetime import date
from pathlib import Path


def _is_valid_number(value) -> bool:
    return (
        not isinstance(value, bool)
        and isinstance(value, (int, float))
        and math.isfinite(value)
    )


def validate_invoice(data: dict) -> list[str]:
    """Validate an extracted invoice dictionary against the invoice schema."""
    errors = []
    required_fields = {
        "invoice_number",
        "invoice_date",
        "vendor",
        "customer",
        "currency",
        "items",
        "subtotal",
        "tax",
        "total",
    }

    missing = required_fields - data.keys()
    if missing:
        errors.append(f"Missing fields: {sorted(missing)}")

    for field in [
        "invoice_number",
        "invoice_date",
        "vendor",
        "customer",
        "currency",
    ]:
        value = data.get(field)
        if value is not None and not isinstance(value, str):
            errors.append(f"{field} must be a string or null")

    invoice_date = data.get("invoice_date")
    if isinstance(invoice_date, str):
        try:
            parsed = date.fromisoformat(invoice_date)
            if parsed.isoformat() != invoice_date:
                raise ValueError()
        except ValueError:
            errors.append("invoice_date must use YYYY-MM-DD")

    items = data.get("items")
    if not isinstance(items, list):
        errors.append("items must be an array")
        items = []

    for index, item in enumerate(items):
        if not isinstance(item, dict):
            errors.append(f"Item {index}: must be an object")
            continue

        for field in [
            "description",
            "quantity",
            "unit_price",
            "amount",
        ]:
            if field not in item:
                errors.append(f"Item {index}: missing {field}")

        description = item.get("description")
        if not isinstance(description, str) or not description.strip():
            errors.append(f"Item {index}: invalid description")

        quantity = item.get("quantity")
        if not _is_valid_number(quantity) or quantity <= 0:
            errors.append(f"Item {index}: quantity must be greater than zero")

        for field in ["unit_price", "amount"]:
            value = item.get(field)
            if not _is_valid_number(value) or value < 0:
                errors.append(f"Item {index}: invalid {field}")

    for field in ["subtotal", "tax", "total"]:
        value = data.get(field)
        if value is not None and (not _is_valid_number(value) or value < 0):
            errors.append(f"{field} must be non-negative or null")

    subtotal = data.get("subtotal")
    tax = data.get("tax")
    total = data.get("total")
    if all(value is not None for value in [subtotal, tax, total]):
        if all(_is_valid_number(value) for value in [subtotal, tax, total]):
            if abs(subtotal + tax - total) > 0.02:
                errors.append("Subtotal plus tax does not equal total")

    return errors


def main():
    if len(sys.argv) != 2:
        print("Usage: python validate_invoice.py invoice.json")
        sys.exit(2)

    input_file = Path(sys.argv[1])
    try:
        data = json.loads(input_file.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Invoice JSON must be an object")

        errors = validate_invoice(data)
        if errors:
            print("VALIDATION FAILED")
            for error in errors:
                print(f"- {error}")
            sys.exit(1)

        print("VALIDATION SUCCESSFUL")
        print("Invoice JSON is valid.")
    except (OSError, json.JSONDecodeError, ValueError) as error:
        print(f"ERROR: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
