import React from 'react';
import './ProblemList.css';

const ProblemList = ({ problems, selectedProblem, onSelectProblem, loading }) => {
    if (loading) {
        return (
            <div className="problem-list">
                <div className="loading-state">
                    <div className="spinner animate-spin"></div>
                    <p className="text-secondary">Loading problems...</p>
                </div>
            </div>
        );
    }

    return (
        <div className="problem-list">
            <div className="problem-list-header">
                <h2>Coding Problems</h2>
                <span className="problem-count">{problems.length} problems</span>
            </div>

            <div className="problems-container">
                {problems.map((problem, index) => (
                    <div
                        key={problem.id}
                        className={`problem-card ${selectedProblem?.id === problem.id ? 'active' : ''}`}
                        onClick={() => onSelectProblem(problem.id)}
                        style={{ animationDelay: `${index * 0.05}s` }}
                    >
                        <div className="problem-card-header">
                            <h3>{problem.title}</h3>
                            <span className={`badge badge-${problem.difficulty.toLowerCase()}`}>
                                {problem.difficulty}
                            </span>
                        </div>
                        <p className="problem-description">{problem.description.slice(0, 120)}...</p>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default ProblemList;
