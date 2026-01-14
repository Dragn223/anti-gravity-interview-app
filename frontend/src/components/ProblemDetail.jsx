import React from 'react';
import './ProblemDetail.css';

const ProblemDetail = ({ problem, onRunCode, loading }) => {
    if (!problem) {
        return (
            <div className="problem-detail-empty">
                <div className="empty-state">
                    <span className="empty-icon">📝</span>
                    <h3>Select a Problem</h3>
                    <p className="text-secondary">Choose a coding problem from the list to get started</p>
                </div>
            </div>
        );
    }

    return (
        <div className="problem-detail">
            <div className="problem-header">
                <div className="problem-title-section">
                    <h1>{problem.title}</h1>
                    <span className={`badge badge-${problem.difficulty.toLowerCase()}`}>
                        {problem.difficulty}
                    </span>
                </div>
            </div>

            <div className="problem-content">
                <section className="problem-section">
                    <h3>Description</h3>
                    <div className="problem-description">
                        {problem.description.split('\n').map((line, i) => (
                            <p key={i}>{line}</p>
                        ))}
                    </div>
                </section>

                {problem.examples && problem.examples.length > 0 && (
                    <section className="problem-section">
                        <h3>Examples</h3>
                        <div className="examples-container">
                            {problem.examples.map((example, index) => (
                                <div key={index} className="example-card">
                                    <div className="example-label">Example {index + 1}</div>
                                    <div className="example-content">
                                        <div className="example-item">
                                            <strong>Input:</strong> <code>{example.input}</code>
                                        </div>
                                        <div className="example-item">
                                            <strong>Output:</strong> <code>{example.output}</code>
                                        </div>
                                        {example.explanation && (
                                            <div className="example-item">
                                                <strong>Explanation:</strong> {example.explanation}
                                            </div>
                                        )}
                                    </div>
                                </div>
                            ))}
                        </div>
                    </section>
                )}

                <section className="problem-actions">
                    <button
                        className="btn btn-success"
                        onClick={onRunCode}
                        disabled={loading}
                    >
                        {loading ? (
                            <>
                                <span className="spinner animate-spin"></span>
                                Running Tests...
                            </>
                        ) : (
                            <>
                                <span>▶️</span>
                                Run Tests
                            </>
                        )}
                    </button>
                    <div className="action-hint">
                        <span className="hint-icon">💡</span>
                        <span className="text-muted">Write your solution in the editor and click "Run Tests"</span>
                    </div>
                </section>
            </div>
        </div>
    );
};

export default ProblemDetail;
