# Invoice Extraction Examples

## Example 1: Complete Invoice

### Input

```text
Invoice Number: INV-2026-001
Date: 2026-11-14
Vendor: ABC Technologies
Customer: XYZ Solutions
Currency: USD
Item: Laptop
Quantity: 2
Unit Price: 1500.00
Amount: 3000.00
Subtotal: 3000.00
Tax: 0.00
Total: 3000.00
```

### Expected Output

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
      "unit_price": 1500.0,
      "amount": 3000.0
    }
  ],
  "subtotal": 3000.0,
  "tax": 0.0,
  "total": 3000.0
}
```

## Example 2: Missing Optional Fields

### Input

```text
Invoice Number: INV-2026-002
Item: Keyboard
Quantity: 1
Unit Price: 50.00
Amount: 50.00
```

### Expected Behaviour

- Extract the available invoice number.
- Extract the line item.
- Use `null` for missing optional fields.
- Do not invent vendor, customer, date or currency.
- Report missing information.

## Example 3: Invalid Quantity

### Input

```text
Item: Mouse
Quantity: -2
Unit Price: 20.00
Amount: 40.00
```

### Expected Behaviour

Report the invalid quantity. Do not silently change `-2` into a positive value.

## Example 4: Inconsistent Invoice Total

### Input

```text
Subtotal: 100.00
Tax: 10.00
Total: 150.00
```

### Expected Behaviour

Report that the subtotal plus tax does not match the total. Do not silently modify any amount.
