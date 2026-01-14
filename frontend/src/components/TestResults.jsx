import React from 'react';
import './TestResults.css';

const TestResults = ({ results, totalTests, passedTests, error }) => {
    if (error) {
        return (
            <div className="test-results">
                <div className="results-header error">
                    <span className="result-icon">❌</span>
                    <h3>Execution Error</h3>
                </div>
                <div className="error-message">
                    <code>{error}</code>
                </div>
            </div>
        );
    }

    if (!results || results.length === 0) {
        return (
            <div className="test-results-empty">
                <div className="empty-state">
                    <span className="empty-icon">🧪</span>
                    <h3>No Results Yet</h3>
                    <p className="text-secondary">Run your code to see test results here</p>
                </div>
            </div>
        );
    }

    const allPassed = passedTests === totalTests;

    return (
        <div className="test-results animate-fade-in">
            <div className={`results-header ${allPassed ? 'success' : 'partial'}`}>
                <span className="result-icon">{allPassed ? '✅' : '⚠️'}</span>
                <div className="results-summary">
                    <h3>{allPassed ? 'All Tests Passed!' : 'Some Tests Failed'}</h3>
                    <p className="results-stats">
                        {passedTests} / {totalTests} tests passed
                    </p>
                </div>
            </div>

            <div className="test-cases-container">
                {results.map((result, index) => (
                    <div
                        key={index}
                        className={`test-case ${result.passed ? 'passed' : 'failed'}`}
                        style={{ animationDelay: `${index * 0.1}s` }}
                    >
                        <div className="test-case-header">
                            <span className="test-icon">
                                {result.passed ? '✓' : '✗'}
                            </span>
                            <span className="test-name">
                                Test Case {index + 1}
                                {result.description && ` - ${result.description}`}
                            </span>
                        </div>

                        <div className="test-case-details">
                            <div className="test-detail">
                                <span className="detail-label">Input:</span>
                                <code className="detail-value">
                                    {JSON.stringify(result.input)}
                                </code>
                            </div>

                            <div className="test-detail">
                                <span className="detail-label">Expected:</span>
                                <code className="detail-value expected">
                                    {JSON.stringify(result.expected)}
                                </code>
                            </div>

                            <div className="test-detail">
                                <span className="detail-label">Actual:</span>
                                <code className={`detail-value ${result.passed ? 'actual-pass' : 'actual-fail'}`}>
                                    {result.actual !== undefined ? JSON.stringify(result.actual) : 'N/A'}
                                </code>
                            </div>

                            {result.error && (
                                <div className="test-error">
                                    <span className="detail-label">Error:</span>
                                    <code className="error-text">{result.error}</code>
                                </div>
                            )}
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default TestResults;
