import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const problemsAPI = {
  // Get all problems
  getAllProblems: async () => {
    const response = await api.get('/problems');
    return response.data.problems;
  },

  // Get a specific problem by ID
  getProblem: async (problemId) => {
    const response = await api.get(`/problems/${problemId}`);
    return response.data;
  },

  // Execute code
  executeCode: async (code, problemId) => {
    const response = await api.post('/execute', {
      code,
      problemId,
    });
    return response.data;
  },
};

export default api;
