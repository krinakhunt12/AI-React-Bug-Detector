# ✨ AI React Bug Detector

A powerful, automated static analysis tool for React projects. Upload your project as a ZIP to instantly detect bugs, anti-patterns, and infinite re-renders. Get AI-powered fix suggestions and download the corrected codebase with one click.

## 🚀 Features

- **Static Bug Detection**: Identifies missing React keys, infinite re-render loops, unsafe null accesses, and missing `useEffect` dependencies.
- **AI-Powered Refinement**: Uses advanced LLMs (Llama 3.1) to refine detected issues with context-specific fixes.
- **Automated Repair**: Apply all suggested fixes to your source code automatically and download the patched project.
- **Premium UI**: Dark-themed, high-performance interface built with React, Tailwind, and Shadcn/UI.
- **FastAPI Backend**: High-performance Python backend for rapid file parsing and AST analysis.

## 🛠️ Technology Stack

- **Frontend**: React 18, TypeScript, Vite, TanStack Query, Tailwind CSS, Lucide Icons.
- **Backend**: FastAPI, Python 3.11+, Ripgrep (for fast searching), AST Parser.
- **AI**: Hugging Face Router API (Llama 3.1 8B).

## 📦 Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+
- [Hugging Face API Token](https://huggingface.co/settings/tokens) (Optional, for AI features)

### Backend Setup

1. Navigate to the `backend` directory.
2. Create a `.env` file from `.env.example`:
   ```env
   HUGGINGFACE_API_TOKEN=your_token_here
   AI_SUGGESTIONS_ENABLED=true
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. Navigate to the `Frontend` directory.
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

## ⚖️ License

MIT License - feel free to use and contribute!

---
Built with ❤️ for better React development.
