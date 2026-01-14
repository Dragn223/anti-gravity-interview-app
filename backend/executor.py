import subprocess
import json
import tempfile
import os
from typing import List
from models import TestResult, TestCase

class CodeExecutor:
    def __init__(self, timeout=5):
        self.timeout = timeout
    
    def execute_code(self, code: str, function_name: str, test_cases: List[TestCase]) -> List[TestResult]:
        """Execute JavaScript code against test cases"""
        results = []
        
        for test_case in test_cases:
            try:
                result = self._run_single_test(code, function_name, test_case)
                results.append(result)
            except Exception as e:
                results.append(TestResult(
                    passed=False,
                    input=test_case.input,
                    expected=test_case.expected,
                    actual=None,
                    error=str(e),
                    description=test_case.description
                ))
        
        return results
    
    def _run_single_test(self, code: str, function_name: str, test_case: TestCase) -> TestResult:
        """Run a single test case"""
        # Create a temporary file with the test code
        with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as f:
            # Build the complete test script
            test_script = self._build_test_script(code, function_name, test_case)
            f.write(test_script)
            temp_file = f.name
        
        try:
            # Execute with Node.js
            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            if result.returncode != 0:
                return TestResult(
                    passed=False,
                    input=test_case.input,
                    expected=test_case.expected,
                    actual=None,
                    error=result.stderr or "Execution failed",
                    description=test_case.description
                )
            
            # Parse the output
            output = result.stdout.strip()
            actual = json.loads(output)
            
            # Compare results (deep equality)
            passed = self._compare_values(actual, test_case.expected)
            
            return TestResult(
                passed=passed,
                input=test_case.input,
                expected=test_case.expected,
                actual=actual,
                description=test_case.description
            )
            
        except subprocess.TimeoutExpired:
            return TestResult(
                passed=False,
                input=test_case.input,
                expected=test_case.expected,
                actual=None,
                error="Timeout: Code took too long to execute",
                description=test_case.description
            )
        except json.JSONDecodeError:
            return TestResult(
                passed=False,
                input=test_case.input,
                expected=test_case.expected,
                actual=None,
                error=f"Invalid output format: {result.stdout}",
                description=test_case.description
            )
        finally:
            # Clean up temp file
            if os.path.exists(temp_file):
                os.unlink(temp_file)
    
    def _build_test_script(self, user_code: str, function_name: str, test_case: TestCase) -> str:
        """Build the complete JavaScript test script"""
        # Convert Python values to JavaScript
        args_str = ', '.join([json.dumps(arg) for arg in test_case.input])
        
        script = f"""
{user_code}

// Execute the function with test inputs
try {{
    const result = {function_name}({args_str});
    console.log(JSON.stringify(result));
}} catch (error) {{
    console.error(error.message);
    process.exit(1);
}}
"""
        return script
    
    def _compare_values(self, actual, expected):
        """Deep comparison of values"""
        if type(actual) != type(expected):
            return False
        
        if isinstance(actual, list):
            if len(actual) != len(expected):
                return False
            # For arrays, check if they contain the same elements (order matters for most cases)
            return actual == expected
        
        return actual == expected
