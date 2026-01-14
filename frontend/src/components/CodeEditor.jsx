import React from 'react';
import Editor from '@monaco-editor/react';
import './CodeEditor.css';

const CodeEditor = ({ code, onChange, language = 'javascript' }) => {
    const editorOptions = {
        minimap: { enabled: false },
        fontSize: 14,
        lineNumbers: 'on',
        roundedSelection: false,
        scrollBeyondLastLine: false,
        automaticLayout: true,
        tabSize: 2,
        wordWrap: 'on',
        theme: 'vs-dark',
        padding: { top: 16, bottom: 16 },
    };

    return (
        <div className="code-editor-container">
            <div className="editor-header">
                <div className="editor-title">
                    <span className="editor-icon">💻</span>
                    <span>Code Editor</span>
                </div>
                <div className="editor-language">
                    <span className="language-badge">{language}</span>
                </div>
            </div>
            <div className="editor-wrapper">
                <Editor
                    height="100%"
                    language={language}
                    value={code}
                    onChange={onChange}
                    options={editorOptions}
                    theme="vs-dark"
                />
            </div>
        </div>
    );
};

export default CodeEditor;
