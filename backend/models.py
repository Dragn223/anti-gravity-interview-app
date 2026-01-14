from pydantic import BaseModel
from typing import List, Optional, Any

class TestCase(BaseModel):
    input: List[Any]
    expected: Any
    description: Optional[str] = None

class Problem(BaseModel):
    id: str
    title: str
    difficulty: str
    description: str
    examples: List[dict]
    testCases: List[TestCase]
    starterCode: str
    functionName: str

class CodeSubmission(BaseModel):
    code: str
    problemId: str

class TestResult(BaseModel):
    passed: bool
    input: List[Any]
    expected: Any
    actual: Any
    error: Optional[str] = None
    description: Optional[str] = None

class ExecutionResponse(BaseModel):
    success: bool
    results: List[TestResult]
    totalTests: int
    passedTests: int
    error: Optional[str] = None
