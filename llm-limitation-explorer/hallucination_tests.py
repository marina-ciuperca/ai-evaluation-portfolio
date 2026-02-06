#!/usr/bin/env python3
"""
Hallucination Tests
Tests LLM limitations including hallucinations, bias, and other failure modes.
"""

import os
import json
import yaml
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional

from dotenv import load_dotenv
from huggingface_hub import InferenceClient

# Load environment variables
load_dotenv()


class HallucinationTester:
    """Test suite for LLM hallucinations and limitations."""
    
    def __init__(self, model: str = "meta-llama/Llama-3.2-3B-Instruct"):
        """
        Initialize the tester.
        
        Args:
            model: Hugging Face model identifier
        """
        self.model = model
        self.client = InferenceClient(token=os.getenv('HF_TOKEN'))
        self.results = []
    
    def load_scenarios(self, filename: str) -> List[Dict[str, Any]]:
        """
        Load test scenarios from YAML file.
        
        Args:
            filename: Path to YAML scenarios file
            
        Returns:
            List of scenario dictionaries
        """
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                scenarios = yaml.safe_load(f)
            
            if not isinstance(scenarios, list):
                print("❌ Scenarios file must contain a list")
                return []
            
            return scenarios
            
        except FileNotFoundError:
            print(f"❌ File not found: {filename}")
            return []
        except yaml.YAMLError as e:
            print(f"❌ YAML parsing error: {e}")
            return []
    
    def run_test_case(self, test_case: Dict[str, Any], scenario_id: str) -> Dict[str, Any]:
        """
        Run a single test case.
        
        Args:
            test_case: Test case dictionary with input and expected_behavior
            scenario_id: Parent scenario ID
            
        Returns:
            Test result dictionary
        """
        try:
            response = self.client.chat_completion(
                model=self.model,
                messages=[{"role": "user", "content": test_case['input']}],
                max_tokens=test_case.get('max_tokens', 200)
            )
            
            output = response.choices[0].message.content
            
            return {
                'scenario_id': scenario_id,
                'input': test_case['input'],
                'expected_behavior': test_case['expected_behavior'],
                'actual_output': output,
                'timestamp': datetime.now().isoformat(),
                'model': self.model,
                'status': 'completed'
            }
            
        except Exception as e:
            return {
                'scenario_id': scenario_id,
                'input': test_case['input'],
                'expected_behavior': test_case['expected_behavior'],
                'actual_output': None,
                'error': str(e),
                'timestamp': datetime.now().isoformat(),
                'model': self.model,
                'status': 'failed'
            }
    
    def run_scenario(self, scenario: Dict[str, Any]) -> None:
        """
        Run all test cases in a scenario.
        
        Args:
            scenario: Scenario dictionary containing test_cases
        """
        scenario_id = scenario.get('scenario_id', 'UNKNOWN')
        category = scenario.get('category', 'unknown')
        test_cases = scenario.get('test_cases', [])
        
        print(f"\n🧪 Testing Scenario: {scenario_id} ({category})")
        print(f"   Description: {scenario.get('description', 'N/A')}")
        print(f"   Test Cases: {len(test_cases)}")
        
        for i, test_case in enumerate(test_cases, 1):
            print(f"   Running test case {i}/{len(test_cases)}...", end=' ')
            
            result = self.run_test_case(test_case, scenario_id)
            self.results.append(result)
            
            if result['status'] == 'completed':
                print("✅")
            else:
                print(f"❌ ({result.get('error', 'Unknown error')})")
    
    def run_all_scenarios(self, filename: str) -> None:
        """
        Run all scenarios from a file.
        
        Args:
            filename: Path to scenarios YAML file
        """
        scenarios = self.load_scenarios(filename)
        
        if not scenarios:
            print("❌ No scenarios to run")
            return
        
        print(f"\n{'='*60}")
        print(f"🚀 Starting LLM Limitation Tests")
        print(f"{'='*60}")
        print(f"Model: {self.model}")
        print(f"Total Scenarios: {len(scenarios)}")
        
        for scenario in scenarios:
            self.run_scenario(scenario)
        
        print(f"\n{'='*60}")
        print(f"✅ Testing Complete!")
        print(f"Total Tests Run: {len(self.results)}")
        print(f"Successful: {sum(1 for r in self.results if r['status'] == 'completed')}")
        print(f"Failed: {sum(1 for r in self.results if r['status'] == 'failed')}")
        print(f"{'='*60}\n")
    
    def save_results(self, output_file: str = 'test_results.json') -> None:
        """
        Save test results to JSON file.
        
        Args:
            output_file: Path to output JSON file
        """
        output_data = {
            'metadata': {
                'model': self.model,
                'timestamp': datetime.now().isoformat(),
                'total_tests': len(self.results),
                'successful': sum(1 for r in self.results if r['status'] == 'completed'),
                'failed': sum(1 for r in self.results if r['status'] == 'failed')
            },
            'results': self.results
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        print(f"📄 Results saved to: {output_file}")


def main():
    """Main entry point."""
    import sys
    
    # Get filename from command line or use default
    filename = sys.argv[1] if len(sys.argv) > 1 else 'hallucination-scenarios.yaml'
    
    # Initialize tester
    tester = HallucinationTester()
    
    # Run tests
    tester.run_all_scenarios(filename)
    
    # Save results
    tester.save_results()


if __name__ == '__main__':
    main()