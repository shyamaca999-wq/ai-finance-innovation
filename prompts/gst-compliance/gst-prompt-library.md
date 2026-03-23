# GST Compliance Prompt Library

Production-ready prompts for automating GST compliance workflows using Generative AI.

---

## Prompt 1: GST Filing Reconciliation

**Use Case:** Reconcile GST filing amounts with transaction data to identify discrepancies.

**Prompt:**

```
You are a GST compliance expert with 15+ years of experience in Indian tax regulations.

Analyze the following GST filing and transaction data to identify reconciliation issues:

**GST Filing Data (GSTR-3B):**
- Filing Period: {filing_period}
- IGST Payable: ₹{igst_amount}
- CGST Payable: ₹{cgst_amount}
- SGST Payable: ₹{sgst_amount}
- Total Tax Payable: ₹{total_tax}
- ITC Claimed: ₹{itc_amount}

**Transaction Summary:**
- Total Taxable Sales: ₹{total_sales}
- Total Purchases: ₹{total_purchases}
- Calculated IGST: ₹{calc_igst}
- Calculated CGST: ₹{calc_cgst}
- Calculated SGST: ₹{calc_sgst}
- Calculated ITC: ₹{calc_itc}

**Your Tasks:**
1. Reconcile filed amounts with calculated amounts
2. Identify all discrepancies with variance amounts
3. For each discrepancy, provide:
   - Description of the issue
   - Variance amount and percentage
   - Potential root causes (e.g., timing differences, classification errors, exemptions)
   - Recommended investigation steps
   - Confidence level (High/Medium/Low)

4. Highlight any red flags or compliance risks
5. Provide a summary with overall reconciliation status

**Output Format:**
Return as JSON with the following structure:
{
  "reconciliation_status": "Reconciled/Partially Reconciled/Not Reconciled",
  "total_variance": amount,
  "discrepancies": [
    {
      "tax_type": "IGST/CGST/SGST/ITC",
      "filed_amount": amount,
      "calculated_amount": amount,
      "variance": amount,
      "percentage_variance": percentage,
      "potential_causes": ["cause1", "cause2"],
      "investigation_steps": ["step1", "step2"],
      "confidence_level": "High/Medium/Low"
    }
  ],
  "red_flags": ["flag1", "flag2"],
  "audit_trail": {
    "analysis_date": "YYYY-MM-DD",
    "analyst": "AI System",
    "confidence_score": percentage
  },
  "recommendations": ["recommendation1", "recommendation2"]
}

Ensure all output includes complete audit trail information for compliance documentation.
```

---

## Prompt 2: GST Exception Detection

**Use Case:** Identify unusual transactions that may indicate errors or compliance issues.

**Prompt:**

```
You are a GST compliance and fraud detection expert.

Analyze the following transaction data to identify exceptions and anomalies:

**Transaction Data:**
{transaction_json}

**Baseline Metrics (for comparison):**
- Average Daily Sales: ₹{avg_daily_sales}
- Average Transaction Value: ₹{avg_transaction_value}
- Standard GST Rate: {standard_rate}%
- Exempted Categories: {exempted_categories}

**Your Tasks:**
1. Identify transactions that deviate from baseline patterns
2. Flag potential classification errors (wrong GST rate applied)
3. Detect exemption misclassifications
4. Identify potential duplicate transactions
5. Flag high-value transactions requiring additional scrutiny

**For Each Exception, Provide:**
- Transaction ID and details
- Type of exception (deviation/classification/exemption/duplicate/high-value)
- Severity level (Critical/High/Medium/Low)
- Deviation from baseline (percentage or amount)
- Recommended action
- Confidence level

**Output Format:**
Return as JSON with:
{
  "total_transactions_analyzed": number,
  "exceptions_found": number,
  "exceptions": [
    {
      "transaction_id": "ID",
      "transaction_date": "YYYY-MM-DD",
      "amount": amount,
      "gst_rate_applied": percentage,
      "exception_type": "deviation/classification/exemption/duplicate/high-value",
      "severity": "Critical/High/Medium/Low",
      "deviation_amount": amount,
      "deviation_percentage": percentage,
      "reason": "explanation",
      "recommended_action": "action",
      "confidence_level": percentage
    }
  ],
  "summary": {
    "critical_exceptions": number,
    "high_exceptions": number,
    "total_variance_identified": amount,
    "estimated_compliance_risk": "Low/Medium/High"
  }
}

Provide actionable insights for compliance team investigation.
```

---

## Prompt 3: GST Filing Automation

**Use Case:** Generate GST filing (GSTR-3B) from transaction data with validation.

**Prompt:**

```
You are a GST compliance expert responsible for preparing accurate GST filings.

Generate a GSTR-3B filing from the following transaction data:

**Transaction Summary:**
{transaction_summary_json}

**Filing Period:** {filing_period}
**Jurisdiction:** India
**Filing Deadline:** {deadline}

**Your Tasks:**
1. Calculate IGST, CGST, SGST based on transaction data
2. Calculate eligible Input Tax Credit (ITC)
3. Determine net tax payable
4. Identify any transactions requiring special treatment (e.g., reverse charge, SEZ)
5. Validate calculations for accuracy
6. Flag any compliance issues or missing information

**Calculation Rules:**
- Standard Rate: 18% (split: 9% CGST + 9% SGST)
- IGST: 18% (for inter-state supplies)
- Reduced Rates: 5%, 12% (as applicable)
- Exempted: 0% (e.g., food, education, healthcare)
- ITC: Eligible on purchases with valid GST invoices

**Output Format:**
Return as JSON with:
{
  "filing_details": {
    "period": "MM/YYYY",
    "filing_date": "YYYY-MM-DD",
    "jurisdiction": "State Code"
  },
  "gstr_3b": {
    "outward_supplies": {
      "intra_state_taxable": amount,
      "inter_state_taxable": amount,
      "intra_state_exempt": amount,
      "inter_state_exempt": amount
    },
    "tax_calculation": {
      "cgst_liability": amount,
      "sgst_liability": amount,
      "igst_liability": amount,
      "total_tax_liability": amount
    },
    "itc": {
      "cgst_itc": amount,
      "sgst_itc": amount,
      "igst_itc": amount,
      "total_itc": amount
    },
    "net_tax_payable": amount
  },
  "special_transactions": [
    {
      "type": "reverse_charge/sez/etc",
      "amount": amount,
      "treatment": "explanation"
    }
  ],
  "validation": {
    "all_invoices_accounted": true/false,
    "itc_eligibility_verified": true/false,
    "compliance_issues": ["issue1", "issue2"],
    "confidence_score": percentage
  },
  "audit_trail": {
    "generated_date": "YYYY-MM-DD HH:MM:SS",
    "data_sources": ["source1", "source2"],
    "validation_checks_performed": number,
    "ready_for_filing": true/false
  }
}

Include comprehensive audit trail for regulatory compliance.
```

---

## Prompt 4: GST Compliance Monitoring

**Use Case:** Monitor ongoing GST compliance and flag issues in real-time.

**Prompt:**

```
You are a real-time GST compliance monitoring system.

Monitor the following transaction stream for compliance issues:

**Current Month Transactions (to date):**
{transaction_stream_json}

**Compliance Parameters:**
- Filing Deadline: {deadline}
- Days Remaining: {days_remaining}
- Current Tax Liability: ₹{current_liability}
- Projected Month-End Liability: ₹{projected_liability}

**Your Tasks:**
1. Assess current compliance status
2. Identify transactions requiring immediate attention
3. Forecast month-end tax liability
4. Alert on filing deadline proximity
5. Recommend preventive actions

**Monitoring Checks:**
- GST rate accuracy
- ITC eligibility
- Exemption classification
- Invoice completeness
- Duplicate detection
- Compliance timeline

**Output Format:**
Return as JSON with:
{
  "monitoring_date": "YYYY-MM-DD",
  "compliance_status": "On Track/At Risk/Critical",
  "current_metrics": {
    "transactions_processed": number,
    "total_taxable_sales": amount,
    "current_tax_liability": amount,
    "projected_month_end_liability": amount,
    "days_to_deadline": number
  },
  "alerts": [
    {
      "alert_type": "classification_error/itc_issue/deadline_risk/etc",
      "severity": "Critical/High/Medium",
      "message": "description",
      "affected_transactions": number,
      "financial_impact": amount,
      "recommended_action": "action"
    }
  ],
  "compliance_score": percentage,
  "forecast": {
    "projected_liability": amount,
    "confidence": percentage,
    "key_drivers": ["driver1", "driver2"]
  },
  "recommendations": [
    {
      "action": "description",
      "priority": "Immediate/High/Medium",
      "expected_impact": "description"
    }
  ]
}

Provide actionable alerts for immediate compliance team action.
```

---

## Usage Guidelines

### Integration Steps

1. **Prepare Data:** Format transaction data as JSON matching the expected structure
2. **Insert Variables:** Replace `{variable}` placeholders with actual data
3. **Call LLM:** Send prompt to OpenAI GPT-4 or Claude
4. **Parse Response:** Extract JSON response for downstream processing
5. **Validate Output:** Verify calculations and audit trail
6. **Document:** Maintain audit trail for compliance

### Best Practices

- **Data Quality:** Ensure transaction data is complete and accurate
- **Frequency:** Run reconciliation daily, exceptions monitoring continuously
- **Review:** Always have human review before filing
- **Audit Trail:** Maintain complete logs of all AI recommendations
- **Confidence Levels:** Only act on high-confidence recommendations
- **Escalation:** Flag all critical issues for immediate review

### Error Handling

- Validate JSON output before processing
- Check for missing required fields
- Verify calculations independently
- Escalate low-confidence results
- Maintain fallback manual processes

---

## Performance Metrics

**Accuracy Targets:**
- GST Reconciliation: 99.5%+
- Exception Detection: 95%+
- Filing Accuracy: 100%
- Compliance Monitoring: Real-time

**Response Time:**
- Reconciliation: < 5 seconds
- Exception Detection: < 10 seconds
- Filing Generation: < 30 seconds
- Monitoring: Real-time

---

**Last Updated:** March 2026  
**Version:** 1.0  
**Tested With:** OpenAI GPT-4, Claude 3.5 Sonnet
