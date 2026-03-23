#!/usr/bin/env python3
"""
GST Compliance Automation Example
Demonstrates how to implement GST reconciliation using Generative AI

Author: Shyam Mehta
Date: March 2026
"""

import json
import os
from datetime import datetime, timedelta
from typing import Dict, List, Any
import hashlib

# Mock OpenAI import (replace with actual openai package)
class MockOpenAI:
    """Mock OpenAI client for demonstration"""
    
    @staticmethod
    def call_gpt(prompt: str) -> str:
        """Mock GPT call - returns sample response"""
        return json.dumps({
            "reconciliation_status": "Reconciled",
            "total_variance": 0,
            "discrepancies": [],
            "audit_trail": {
                "analysis_date": datetime.now().isoformat(),
                "analyst": "AI System",
                "confidence_score": 0.98
            },
            "recommendations": ["Filing ready for submission"]
        })


class GSTComplianceAutomation:
    """Main class for GST compliance automation"""
    
    def __init__(self, api_key: str = None):
        """Initialize GST automation system"""
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.audit_trail = []
        self.mock_openai = MockOpenAI()
    
    def extract_transactions(self, start_date: str, end_date: str) -> List[Dict]:
        """
        Extract transactions from finance system
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
        
        Returns:
            List of transaction dictionaries
        """
        print(f"[EXTRACT] Fetching transactions from {start_date} to {end_date}")
        
        # Mock transaction data
        transactions = [
            {
                "transaction_id": "TXN_001",
                "date": start_date,
                "description": "Sale to Customer A",
                "amount": 100000,
                "gst_rate": 0.18,
                "gst_amount": 18000,
                "category": "Sales"
            },
            {
                "transaction_id": "TXN_002",
                "date": start_date,
                "description": "Purchase from Vendor B",
                "amount": 50000,
                "gst_rate": 0.18,
                "gst_amount": 9000,
                "category": "Purchases"
            },
            {
                "transaction_id": "TXN_003",
                "date": end_date,
                "description": "Service Revenue",
                "amount": 200000,
                "gst_rate": 0.18,
                "gst_amount": 36000,
                "category": "Sales"
            }
        ]
        
        print(f"[EXTRACT] Retrieved {len(transactions)} transactions")
        return transactions
    
    def validate_transactions(self, transactions: List[Dict]) -> Dict[str, Any]:
        """
        Validate transaction data quality
        
        Args:
            transactions: List of transactions
        
        Returns:
            Validation result dictionary
        """
        print("[VALIDATE] Checking data quality...")
        
        issues = []
        
        # Check required fields
        required_fields = ['transaction_id', 'amount', 'gst_rate', 'gst_amount']
        for txn in transactions:
            for field in required_fields:
                if field not in txn:
                    issues.append(f"Missing field '{field}' in {txn.get('transaction_id', 'unknown')}")
        
        # Check for negative amounts
        for txn in transactions:
            if txn.get('amount', 0) < 0:
                issues.append(f"Negative amount in {txn['transaction_id']}")
        
        # Check for invalid GST rates
        valid_rates = [0, 0.05, 0.12, 0.18, 0.28]
        for txn in transactions:
            if txn.get('gst_rate') not in valid_rates:
                issues.append(f"Invalid GST rate in {txn['transaction_id']}: {txn.get('gst_rate')}")
        
        is_valid = len(issues) == 0
        print(f"[VALIDATE] Validation {'PASSED' if is_valid else 'FAILED'}")
        
        return {
            "is_valid": is_valid,
            "issues": issues,
            "record_count": len(transactions),
            "validation_date": datetime.now().isoformat()
        }
    
    def prepare_for_ai(self, transactions: List[Dict]) -> str:
        """
        Prepare transaction data for AI processing
        
        Args:
            transactions: List of transactions
        
        Returns:
            JSON string formatted for AI
        """
        print("[PREPARE] Formatting data for AI processing...")
        
        # Calculate summary statistics
        total_sales = sum(t['amount'] for t in transactions if t['category'] == 'Sales')
        total_purchases = sum(t['amount'] for t in transactions if t['category'] == 'Purchases')
        total_gst = sum(t['gst_amount'] for t in transactions)
        
        # Create summary
        summary = {
            "period": {
                "start_date": transactions[0]['date'] if transactions else None,
                "end_date": transactions[-1]['date'] if transactions else None
            },
            "totals": {
                "transaction_count": len(transactions),
                "total_sales": total_sales,
                "total_purchases": total_purchases,
                "total_gst": total_gst
            },
            "transactions": transactions
        }
        
        data_json = json.dumps(summary, indent=2)
        print(f"[PREPARE] Data prepared ({len(data_json)} bytes)")
        
        return data_json
    
    def create_gst_reconciliation_prompt(self, data_json: str) -> str:
        """
        Create GST reconciliation prompt
        
        Args:
            data_json: Prepared transaction data
        
        Returns:
            Formatted prompt for AI
        """
        prompt = f"""You are a GST compliance expert with 15+ years of experience.

Analyze the following transaction data and perform GST reconciliation:

{data_json}

Your tasks:
1. Reconcile filed amounts with transaction totals
2. Identify any discrepancies
3. Flag compliance issues
4. Provide recommendations

Return response as valid JSON with:
{{
  "reconciliation_status": "Reconciled/Partially Reconciled/Not Reconciled",
  "total_variance": amount,
  "discrepancies": [...],
  "audit_trail": {{
    "analysis_date": "YYYY-MM-DD",
    "analyst": "AI System",
    "confidence_score": percentage
  }},
  "recommendations": [...]
}}"""
        
        return prompt
    
    def process_with_ai(self, prompt: str) -> Dict[str, Any]:
        """
        Process data with AI
        
        Args:
            prompt: Formatted prompt
        
        Returns:
            AI response dictionary
        """
        print("[AI] Sending to AI for analysis...")
        
        try:
            # In production, use actual OpenAI API
            # response = openai.ChatCompletion.create(...)
            response_text = self.mock_openai.call_gpt(prompt)
            
            result = json.loads(response_text)
            print("[AI] Analysis complete")
            
            return {
                "success": True,
                "response": result,
                "timestamp": datetime.now().isoformat()
            }
        
        except Exception as e:
            print(f"[AI] Error: {str(e)}")
            return {
                "success": False,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }
    
    def validate_ai_output(self, analysis: Dict) -> Dict[str, Any]:
        """
        Validate AI output
        
        Args:
            analysis: AI analysis result
        
        Returns:
            Validation result
        """
        print("[VALIDATE] Validating AI output...")
        
        issues = []
        
        # Check required fields
        required_fields = ['reconciliation_status', 'total_variance']
        for field in required_fields:
            if field not in analysis:
                issues.append(f"Missing required field: {field}")
        
        # Check confidence score
        confidence = analysis.get('audit_trail', {}).get('confidence_score', 0)
        if confidence < 0.7:
            issues.append(f"Low confidence score: {confidence}")
        
        is_valid = len(issues) == 0
        print(f"[VALIDATE] Output validation {'PASSED' if is_valid else 'FAILED'}")
        
        return {
            "is_valid": is_valid,
            "issues": issues,
            "confidence_score": confidence
        }
    
    def log_audit_trail(self, transaction_id: str, input_data: str, 
                       analysis: Dict, validation: Dict, action: str) -> Dict:
        """
        Log complete audit trail for compliance
        
        Args:
            transaction_id: Transaction identifier
            input_data: Input data sent to AI
            analysis: AI analysis result
            validation: Validation result
            action: Action taken
        
        Returns:
            Audit record
        """
        print("[AUDIT] Logging audit trail...")
        
        audit_record = {
            "audit_id": f"AUDIT_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            "transaction_id": transaction_id,
            "timestamp": datetime.now().isoformat(),
            "input": {
                "data_hash": hashlib.sha256(input_data.encode()).hexdigest()[:16],
                "data_size": len(input_data)
            },
            "ai_processing": {
                "model": "gpt-4",
                "confidence_score": validation.get('confidence_score', 0)
            },
            "validation": {
                "passed": validation['is_valid'],
                "issues": validation.get('issues', [])
            },
            "action": {
                "type": action,
                "timestamp": datetime.now().isoformat(),
                "user": "AI_SYSTEM"
            }
        }
        
        self.audit_trail.append(audit_record)
        print(f"[AUDIT] Audit record created: {audit_record['audit_id']}")
        
        return audit_record
    
    def run_reconciliation(self, start_date: str = None, end_date: str = None) -> Dict[str, Any]:
        """
        Run complete GST reconciliation workflow
        
        Args:
            start_date: Start date (default: 30 days ago)
            end_date: End date (default: today)
        
        Returns:
            Complete reconciliation result
        """
        print("\n" + "="*60)
        print("GST COMPLIANCE AUTOMATION - RECONCILIATION WORKFLOW")
        print("="*60 + "\n")
        
        # Set default dates
        if not end_date:
            end_date = datetime.now().strftime("%Y-%m-%d")
        if not start_date:
            start_date = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d")
        
        # Step 1: Extract
        transactions = self.extract_transactions(start_date, end_date)
        
        # Step 2: Validate
        validation = self.validate_transactions(transactions)
        if not validation['is_valid']:
            return {
                "success": False,
                "error": "Data validation failed",
                "issues": validation['issues']
            }
        
        # Step 3: Prepare
        data_json = self.prepare_for_ai(transactions)
        
        # Step 4: Create prompt
        prompt = self.create_gst_reconciliation_prompt(data_json)
        
        # Step 5: Process with AI
        ai_result = self.process_with_ai(prompt)
        if not ai_result['success']:
            return {
                "success": False,
                "error": "AI processing failed",
                "details": ai_result['error']
            }
        
        # Step 6: Validate output
        output_validation = self.validate_ai_output(ai_result['response'])
        
        # Step 7: Log audit trail
        audit = self.log_audit_trail(
            f"GST_RECON_{start_date}",
            data_json,
            ai_result['response'],
            output_validation,
            "RECONCILIATION"
        )
        
        # Step 8: Return results
        print("\n" + "="*60)
        print("RECONCILIATION RESULTS")
        print("="*60)
        print(f"Status: {ai_result['response'].get('reconciliation_status', 'Unknown')}")
        print(f"Variance: ₹{ai_result['response'].get('total_variance', 0):,.2f}")
        print(f"Confidence: {output_validation['confidence_score']:.1%}")
        print(f"Audit ID: {audit['audit_id']}")
        print("="*60 + "\n")
        
        return {
            "success": True,
            "reconciliation": ai_result['response'],
            "validation": output_validation,
            "audit_trail": audit
        }


def main():
    """Main execution function"""
    
    # Initialize automation system
    automation = GSTComplianceAutomation()
    
    # Run reconciliation
    result = automation.run_reconciliation()
    
    # Print results
    if result['success']:
        print("✓ Reconciliation completed successfully")
        print(json.dumps(result['reconciliation'], indent=2))
    else:
        print("✗ Reconciliation failed")
        print(f"Error: {result.get('error', 'Unknown error')}")
    
    # Print audit trail
    print("\nAudit Trail:")
    print(json.dumps(automation.audit_trail, indent=2))


if __name__ == "__main__":
    main()
