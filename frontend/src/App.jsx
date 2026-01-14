import React, { useState, useEffect } from 'react';
import ProblemList from './components/ProblemList';
import ProblemDetail from './components/ProblemDetail';
import CodeEditor from './components/CodeEditor';
import TestResults from './components/TestResults';
import { problemsAPI } from './services/api';
import './App.css';

function App() {
  const [problems, setProblems] = useState([]);
  const [selectedProblemId, setSelectedProblemId] = useState(null);
  const [selectedProblem, setSelectedProblem] = useState(null);
  const [code, setCode] = useState('');
  const [testResults, setTestResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [problemsLoading, setProblemsLoading] = useState(true);

  // Fetch all problems on mount
  useEffect(() => {
    fetchProblems();
  }, []);

  // Fetch specific problem when selected
  useEffect(() => {
    if (selectedProblemId) {
      fetchProblemDetails(selectedProblemId);
    }
  }, [selectedProblemId]);

  const fetchProblems = async () => {
    try {
      setProblemsLoading(true);
      const data = await problemsAPI.getAllProblems();
      setProblems(data);
    } catch (error) {
      console.error('Error fetching problems:', error);
    } finally {
      setProblemsLoading(false);
    }
  };

  const fetchProblemDetails = async (problemId) => {
    try {
      const problem = await problemsAPI.getProblem(problemId);
      setSelectedProblem(problem);
      setCode(problem.starterCode);
      setTestResults(null); // Clear previous results
    } catch (error) {
      console.error('Error fetching problem details:', error);
    }
  };

  const handleRunCode = async () => {
    if (!selectedProblem || !code.trim()) {
      return;
    }

    try {
      setLoading(true);
      const result = await problemsAPI.executeCode(code, selectedProblem.id);
      setTestResults(result);
    } catch (error) {
      console.error('Error executing code:', error);
      setTestResults({
        success: false,
        results: [],
        totalTests: 0,
        passedTests: 0,
        error: error.message || 'Failed to execute code. Please check your code and try again.',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <div className="header-content">
          <div className="logo-section">
            <span className="logo-icon">⚡</span>
            <h1 className="app-title">JS Interview Practice</h1>
          </div>
          <p className="app-tagline">Master coding interviews with real-time practice</p>
        </div>
      </header>

      <main className="app-main">
        <div className="layout-container">
          {/* Left Sidebar - Problem List */}
          <aside className="sidebar">
            <ProblemList
              problems={problems}
              selectedProblem={selectedProblem}
              onSelectProblem={setSelectedProblemId}
              loading={problemsLoading}
            />
          </aside>

          {/* Center - Problem Detail & Code Editor */}
          <section className="main-content">
            <div className="problem-section">
              <ProblemDetail
                problem={selectedProblem}
                onRunCode={handleRunCode}
                loading={loading}
              />
            </div>
            <div className="editor-section">
              <CodeEditor
                code={code}
                onChange={setCode}
                language="javascript"
              />
            </div>
          </section>

          {/* Right Sidebar - Test Results */}
          <aside className="results-sidebar">
            <TestResults
              results={testResults?.results}
              totalTests={testResults?.totalTests}
              passedTests={testResults?.passedTests}
              error={testResults?.error}
            />
          </aside>
        </div>
      </main>
    </div>
  );
}

export default App;
