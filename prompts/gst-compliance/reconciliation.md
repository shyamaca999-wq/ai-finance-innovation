# GST Reconciliation Prompt Templates

## Template 1: GST Filing vs. Transaction Reconciliation

### Prompt

```
You are a GST compliance expert with 15+ years of experience in Indian tax compliance.

Analyze the following GST filing data and transaction records to identify discrepancies:

GST FILING DATA:
- Filing Period: [period]
- SGST Amount: [amount]
- CGST Amount: [amount]
- IGST Amount: [amount]
- Total Tax Liability: [amount]
- Input Tax Credit Claimed: [amount]
- Net Tax Payable: [amount]

TRANSACTION DATA:
- Total Outward Supplies (Taxable): [amount]
- Total Outward Supplies (Exempt): [amount]
- Total Inward Supplies: [amount]
- Total Input Tax Available: [amount]
- Transactions Processed: [count]

TASK:
1. Reconcile GST filing with transaction data
2. Identify any discrepancies between filed amounts and transaction totals
3. For each discrepancy, provide:
   - Description of the issue
   - Variance amount and percentage
   - Potential causes (data entry error, timing difference, classification issue, etc.)
   - Recommended action
   - Confidence level (High/Medium/Low)

OUTPUT FORMAT:
Provide response as structured JSON:
{
  "reconciliation_status": "Matched/Discrepancy Found",
  "total_variance": {
    "amount": 0,
    "percentage": 0
  },
  "discrepancies": [
    {
      "field": "SGST Amount",
      "filed_amount": 0,
      "transaction_amount": 0,
      "variance": 0,
      "potential_causes": [],
      "recommended_action": "",
      "confidence": "High"
    }
  ],
  "summary": "",
  "next_steps": []
}
```

---

## Template 2: GST Exception Detection

### Prompt

```
You are a GST compliance expert. Analyze transaction data for exceptions and anomalies.

TRANSACTION DATA:
[transaction_details]

BASELINE METRICS:
- Average Transaction Value: [amount]
- Average Tax Rate: [percentage]
- Monthly Trend: [trend]
- Peer Comparison: [comparison]

TASK:
1. Identify transactions or patterns that deviate from baseline
2. Flag potential exceptions:
   - Unusually high/low transaction values
   - Incorrect tax rate application
   - Missing GST classification
   - Duplicate transactions
   - Timing anomalies
3. For each exception, provide:
   - Exception description
   - Deviation from baseline
   - Risk level (High/Medium/Low)
   - Recommended investigation steps

OUTPUT FORMAT:
Provide as JSON with exception list and risk assessment.
```

---

## Template 3: GST Filing Automation

### Prompt

```
You are a GST compliance expert. Generate GST filing based on transaction data.

TRANSACTION SUMMARY:
- Outward Supplies (Taxable): [details]
- Outward Supplies (Exempt): [details]
- Inward Supplies: [details]
- Input Tax Available: [details]

FILING REQUIREMENTS:
- Filing Period: [period]
- Jurisdiction: [jurisdiction]
- Applicable Rules: [rules]

TASK:
1. Calculate GST liability:
   - SGST on outward supplies
   - CGST on outward supplies
   - IGST on outward supplies
   - Less: Input Tax Credit
   - Net Tax Payable
2. Identify any compliance issues or missing information
3. Generate filing summary with audit trail

OUTPUT FORMAT:
Provide structured filing summary with:
- Calculated amounts
- Compliance verification
- Audit trail (data sources, calculation methodology)
- Confidence level for each amount
```

---

## Template 4: GST Compliance Monitoring

### Prompt

```
You are a GST compliance expert. Monitor GST compliance status.

COMPLIANCE CHECKLIST:
- GST Registration Status: [status]
- Filing Deadlines: [dates]
- Recent Filings: [status]
- Pending Reconciliations: [count]
- Audit Status: [status]

RECENT TRANSACTIONS:
[transaction_summary]

TASK:
1. Verify compliance with GST requirements:
   - Registration validity
   - Filing timeliness
   - Tax payment status
   - Input credit eligibility
2. Identify any compliance gaps or risks
3. Provide compliance status report with:
   - Compliance score (0-100)
   - Risk areas
   - Recommended actions
   - Timeline for remediation

OUTPUT FORMAT:
Provide as structured compliance report.
```

---

## Template 5: GST Rate Classification Review

### Prompt

```
You are a GST compliance expert. Review GST rate classification for accuracy.

TRANSACTION DETAILS:
- Item Description: [description]
- HSN Code: [code]
- Applied GST Rate: [rate]
- Transaction Value: [amount]

GST RATE RULES:
[applicable_rules]

TASK:
1. Verify correct GST rate classification
2. Check HSN code accuracy
3. Identify any classification errors
4. Provide:
   - Classification assessment (Correct/Incorrect)
   - Correct rate if different
   - Applicable rules and references
   - Impact of any errors
   - Recommended action

OUTPUT FORMAT:
Provide as structured classification review.
```

---

## Best Practices for GST Prompts

### 1. Data Preparation

- Ensure transaction data is complete and accurate
- Include all relevant dates and amounts
- Provide baseline data for comparison
- Include applicable GST rules and thresholds

### 2. Context Provision

- Specify filing period and jurisdiction
- Include recent compliance history
- Provide peer comparison data
- Reference applicable GST rules

### 3. Output Validation

- Always request structured output (JSON)
- Include confidence levels
- Request audit trail information
- Ask for specific recommendations

### 4. Error Handling

- Request handling of incomplete data
- Ask for flagging of uncertain items
- Request escalation of high-risk items
- Include manual review recommendations

---

## Integration Example

```python
import json
from openai import OpenAI

def reconcile_gst_filing(filing_data, transaction_data):
    """
    Reconcile GST filing with transaction data using AI.
    """
    client = OpenAI()
    
    prompt = f"""
    You are a GST compliance expert.
    
    GST Filing Data:
    {json.dumps(filing_data, indent=2)}
    
    Transaction Data:
    {json.dumps(transaction_data, indent=2)}
    
    Reconcile the filing with transactions and identify discrepancies.
    Provide response as JSON.
    """
    
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2  # Low temperature for consistency
    )
    
    return json.loads(response.choices[0].message.content)

# Usage
filing_data = {
    "period": "Jan 2025",
    "sgst": 100000,
    "cgst": 100000,
    "igst": 0
}

transaction_data = {
    "outward_supplies": 1000000,
    "input_tax": 95000
}

result = reconcile_gst_filing(filing_data, transaction_data)
print(json.dumps(result, indent=2))
```

---

## Audit Trail Documentation

For every GST prompt execution, maintain:

1. **Input Data**
   - Filing period and amounts
   - Transaction data used
   - Baseline metrics
   - Timestamp

2. **AI Response**
   - Full prompt and response
   - Model used and parameters
   - Confidence levels
   - Reasoning provided

3. **Action Taken**
   - Manual review result
   - Approval status
   - Any corrections made
   - Final filing status

4. **Compliance Verification**
   - Regulatory compliance check
   - Audit readiness
   - Documentation completeness
   - Sign-off

---

**Last Updated:** March 2026  
**Version:** 1.0
