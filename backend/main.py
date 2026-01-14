from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import CodeSubmission, ExecutionResponse
from problems import get_all_problems, get_problem_by_id
from executor import CodeExecutor

app = FastAPI(title="JS Interview Coding Practice API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize code executor
executor = CodeExecutor(timeout=5)

@app.get("/")
async def root():
    return {"message": "JS Interview Coding Practice API", "status": "running"}

@app.get("/api/problems")
async def list_problems():
    """Get all available coding problems"""
    return {"problems": get_all_problems()}

@app.get("/api/problems/{problem_id}")
async def get_problem(problem_id: str):
    """Get a specific problem by ID"""
    problem = get_problem_by_id(problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")
    return problem

@app.post("/api/execute", response_model=ExecutionResponse)
async def execute_code(submission: CodeSubmission):
    """Execute user code against test cases"""
    try:
        # Get the problem
        problem = get_problem_by_id(submission.problemId)
        if not problem:
            raise HTTPException(status_code=404, detail="Problem not found")
        
        # Execute the code
        results = executor.execute_code(
            submission.code,
            problem.functionName,
            problem.testCases
        )
        
        # Calculate statistics
        total_tests = len(results)
        passed_tests = sum(1 for r in results if r.passed)
        
        return ExecutionResponse(
            success=passed_tests == total_tests,
            results=results,
            totalTests=total_tests,
            passedTests=passed_tests
        )
    
    except Exception as e:
        return ExecutionResponse(
            success=False,
            results=[],
            totalTests=0,
            passedTests=0,
            error=str(e)
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
