#!/usr/bin/env python3
"""
Scenario Validator
Validates YAML test scenarios against a JSON schema for AI evaluation testing.
"""

import sys
import json
from pathlib import Path
from typing import List, Dict, Any, Tuple

import yaml
from jsonschema import validate, ValidationError, Draft7Validator
from jsonschema.exceptions import SchemaError


class ScenarioValidator:
    """Validates AI evaluation scenarios against a JSON schema."""
    
    def __init__(self, schema_path: str = 'scenario-schema.json'):
        """
        Initialize validator with schema.
        
        Args:
            schema_path: Path to the JSON schema file
        """
        self.schema = self._load_schema(schema_path)
        self.validator = Draft7Validator(self.schema)
    
    def _load_schema(self, schema_path: str) -> Dict[str, Any]:
        """Load and parse JSON schema."""
        try:
            with open(schema_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"❌ Schema file not found: {schema_path}")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"❌ Invalid JSON in schema file: {e}")
            sys.exit(1)
    
    def _format_error_message(self, error: ValidationError) -> str:
        """
        Convert ValidationError to human-readable message.
        Mirrors the JavaScript switch statement logic.
        """
        keyword = error.validator
        path = '.'.join(str(p) for p in error.absolute_path) if error.absolute_path else 'root'
        
        if keyword == 'required':
            missing = error.message.split("'")[1]
            return f"Missing required field: {missing}"
        
        elif keyword == 'enum':
            allowed = error.validator_value
            return f"Invalid value at {path}: \"{error.instance}\". Allowed values: {', '.join(map(str, allowed))}"
        
        elif keyword == 'minLength':
            minimum = error.validator_value
            return f"Field {path} is too short (minimum {minimum} characters)"
        
        elif keyword == 'pattern':
            pattern = error.validator_value
            return f"Field {path} doesn't match required pattern: {pattern}"
        
        elif keyword == 'type':
            expected = error.validator_value
            actual = type(error.instance).__name__
            return f"Field {path} has wrong type. Expected: {expected}, got: {actual}"
        
        elif keyword == 'minItems':
            minimum = error.validator_value
            return f"Array {path} must have at least {minimum} items"
        
        else:
            return f"{path}: {error.message}"
    
    def validate_scenario(self, scenario: Dict[str, Any], index: int) -> bool:
        """
        Validate a single scenario.
        
        Args:
            scenario: The scenario dict to validate
            index: Scenario index for display purposes
            
        Returns:
            True if valid, False otherwise
        """
        errors = list(self.validator.iter_errors(scenario))
        
        if errors:
            scenario_id = scenario.get('scenario_id', 'MISSING')
            print(f"\n❌ Scenario {index + 1} (ID: {scenario_id}) - INVALID")
            print("Errors:")
            
            for error in errors:
                message = self._format_error_message(error)
                print(f"  - {message}")
            
            return False
        
        scenario_id = scenario.get('scenario_id', 'UNKNOWN')
        print(f"✅ Scenario {index + 1} (ID: {scenario_id}) - VALID")
        return True
    
    def validate_file(self, filename: str) -> Tuple[int, int]:
        """
        Validate all scenarios in a YAML file.
        
        Args:
            filename: Path to YAML file containing scenarios
            
        Returns:
            Tuple of (valid_count, invalid_count)
        """
        try:
            # Load YAML file
            with open(filename, 'r', encoding='utf-8') as f:
                scenarios = yaml.safe_load(f)
            
            if not isinstance(scenarios, list):
                print('❌ File must contain an array of scenarios')
                return 0, 0
            
            print(f"\n📋 Validating {len(scenarios)} scenario(s) from {filename}\n")
            print('=' * 60)
            
            valid_count = 0
            invalid_count = 0
            
            for index, scenario in enumerate(scenarios):
                if self.validate_scenario(scenario, index):
                    valid_count += 1
                else:
                    invalid_count += 1
            
            print('\n' + '=' * 60)
            print(f"\n📊 Summary: {valid_count} valid, {invalid_count} invalid\n")
            
            return valid_count, invalid_count
            
        except FileNotFoundError:
            print(f"❌ File not found: {filename}")
            return 0, 0
        except yaml.YAMLError as e:
            print(f"❌ YAML parsing error: {e}")
            return 0, 0
        except Exception as e:
            print(f"❌ Error: {e}")
            return 0, 0


def main():
    """Main entry point."""
    # Get filename from command line args or use default
    filename = sys.argv[1] if len(sys.argv) > 1 else 'test-scenarios.yaml'
    
    # Create validator and run
    validator = ScenarioValidator()
    validator.validate_file(filename)


if __name__ == '__main__':
    main()