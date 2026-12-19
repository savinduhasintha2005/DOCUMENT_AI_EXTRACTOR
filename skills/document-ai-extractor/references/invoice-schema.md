# Invoice JSON Schema

## Purpose

Define the required JSON structure for extracted invoice data.

## Root Fields

| Field | Type | Nullable |
|---|---|---|
| `invoice_number` | string | Yes |
| `invoice_date` | string | Yes |
| `vendor` | string | Yes |
| `customer` | string | Yes |
| `currency` | string | Yes |
| `items` | array | No |
| `subtotal` | number | Yes |
| `tax` | number | Yes |
| `total` | number | Yes |

## Invoice Item Fields

| Field | Type | Validation |
|---|---|---|
| `description` | string | Must not be empty |
| `quantity` | number | Greater than zero |
| `unit_price` | number | Zero or greater |
| `amount` | number | Zero or greater |

## JSON Output

```json
{
  "invoice_number": "INV-2026-001",
  "invoice_date": "2026-11-14",
  "vendor": "ABC Technologies",
  "customer": "XYZ Solutions",
  "currency": "USD",
  "items": [
    {
      "description": "Laptop",
      "quantity": 2,
      "unit_price": 1500.00,
      "amount": 3000.00
    }
  ],
  "subtotal": 3000.00,
  "tax": 0.00,
  "total": 3000.00
}
```

## Validation Rules

1. Use `YYYY-MM-DD` for invoice dates.
2. Quantities must be greater than zero.
3. Unit prices cannot be negative.
4. Item amounts cannot be negative.
5. Subtotal, tax and total cannot be negative.
6. When subtotal, tax and total are all present: `subtotal + tax` must equal `total`, within `0.02`.
7. Missing optional values must be `null`.
8. Missing line items must be represented by `[]`.
9. Preserve the original currency.
10. Never fabricate missing values.
