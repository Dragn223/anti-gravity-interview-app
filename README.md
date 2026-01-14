# JS Interview Coding Practice

A full-stack application for practicing JavaScript interview coding problems with real-time code execution and testing.

## Features

- 🚀 **Real-time Code Execution**: Run and test your JavaScript code instantly
- 💻 **Monaco Editor**: VS Code-like editing experience with syntax highlighting
- 📝 **6 Coding Problems**: Curated selection of interview problems (Easy to Medium difficulty)
- ✅ **Automated Testing**: Multiple test cases for each problem with detailed results
- 🎨 **Modern UI**: Beautiful dark theme with glassmorphism and smooth animations
- ⚡ **Fast**: Built with Vite for lightning-fast development and builds

## Tech Stack

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool and dev server
- **Monaco Editor** - Code editor component
- **Axios** - HTTP client
- **CSS3** - Custom design system with CSS variables

### Backend
- **FastAPI** - Python web framework
- **Python 3.8+** - Programming language
- **Node.js** - JavaScript runtime for code execution
- **Uvicorn** - ASGI server

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn

## Installation

### 1. Clone the repository

```bash
cd /Users/divakardevaraji/Documents/antigravity
```

### 2. Setup Backend

```bash
cd backend

# Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Setup Frontend

```bash
cd frontend

# Install dependencies
npm install
```

## Running the Application

You'll need to run both the backend and frontend servers.

### Terminal 1 - Start Backend Server

```bash
cd backend
uvicorn main:app --reload
```

The backend API will be available at `http://localhost:8000`

### Terminal 2 - Start Frontend Server

```bash
cd frontend
npm run dev
```

The frontend will be available at `http://localhost:5173` (or the next available port)

## Usage

1. Open your browser and navigate to the frontend URL (typically `http://localhost:5173`)
2. Select a coding problem from the list on the left
3. Read the problem description and examples in the center panel
4. Write your solution in the Monaco code editor
5. Click "Run Tests" to execute your code against test cases
6. View the test results in the right panel

## Available Problems

1. **Two Sum** (Easy) - Find two numbers that add up to a target
2. **Reverse String** (Easy) - Reverse an array of characters in-place
3. **Valid Palindrome** (Easy) - Check if a string is a palindrome
4. **Fizz Buzz** (Easy) - Classic FizzBuzz problem
5. **Maximum Subarray** (Medium) - Find the contiguous subarray with the largest sum
6. **Valid Anagram** (Easy) - Check if two strings are anagrams

## API Endpoints

- `GET /` - Health check
- `GET /api/problems` - Get all problems (without test cases)
- `GET /api/problems/{problem_id}` - Get a specific problem with test cases
- `POST /api/execute` - Execute code against test cases

## Project Structure

```
antigravity/
├── backend/
│   ├── main.py           # FastAPI application
│   ├── models.py         # Pydantic models
│   ├── problems.py       # Problem database
│   ├── executor.py       # Code execution service
│   └── requirements.txt  # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── services/     # API services
│   │   ├── App.jsx       # Main App component
│   │   ├── App.css       # App styles
│   │   ├── index.css     # Global styles & design system
│   │   └── main.jsx      # Entry point
│   ├── index.html        # HTML template
│   ├── package.json      # npm dependencies
│   └── vite.config.js    # Vite configuration
└── README.md
```

## Security Note

⚠️ **Development Mode**: The current implementation executes user code using Node.js subprocesses with timeout limits. This is suitable for development and learning purposes.

For production deployment, consider:
- Using containerized execution environments (Docker)
- Implementing rate limiting
- Adding authentication and authorization
- Using serverless execution (AWS Lambda, Google Cloud Functions)
- Implementing code sandboxing solutions

## Development

### Adding New Problems

1. Edit `backend/problems.py`
2. Add a new `Problem` instance to the `PROBLEMS` list
3. Include test cases with expected outputs
4. Restart the backend server

### Customizing the UI

- Modify `frontend/src/index.css` to change the design system (colors, spacing, etc.)
- Component styles are in separate CSS files alongside each component

## License

MIT

## Contributing

Contributions are welcome! Feel free to submit issues or pull requests.
