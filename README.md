# AI Shopping Agent

An intelligent shopping assistant built with FastAPI, Streamlit, LangChain, and LangGraph. It leverages Google's Gemini LLM to help users find the best products based on their specific requirements. The agent interacts with a PostgreSQL database to search for products, check ratings, and analyze reviews to provide personalized recommendations.

## Technologies Used

- **Frontend**: [Streamlit](https://streamlit.io/) for a beautiful, sleek, and modern chat interface.
- **Backend API**: [FastAPI](https://fastapi.tiangolo.com/) for building the REST API.
- **AI/LLM**: [Google Generative AI (Gemini 2.5 Flash)](https://ai.google.dev/) for intelligent natural language processing.
- **Agent Orchestration**: [LangChain](https://python.langchain.com/) and [LangGraph](https://langchain-ai.github.io/langgraph/) (ReAct agent architecture).
- **Database**: [PostgreSQL](https://www.postgresql.org/) for storing products and reviews.
- **Database Driver**: `psycopg2`
- **Dependency Management**: `uv` (or standard `pip` with `pyproject.toml`).
- **Data Generation**: `Faker` to mock product and review data.

## Project Structure

- `frontend.py`: The entry point for the Streamlit web interface.
- `main.py`: The entry point for the FastAPI application.
- `agent.py`: Defines the LangGraph ReAct agent, system prompts, and LLM configuration.
- `tools/`: Contains the tools the agent uses to interact with the database.
- `services/`: Contains database interaction logic.
- `data_insertion_script.py`: A utility script to populate the PostgreSQL database with mock data.

## Initial Setup & How to Run

### Prerequisites

- Python 3.13 or higher.
- A running instance of PostgreSQL.
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or standard `pip`.
- A Google Gemini API Key.

### 1. Install Dependencies

Using `uv` (recommended):
```bash
uv sync
```
Alternatively, using `pip`:
```bash
pip install -e .
```

### 2. Environment Variables Configuration

Copy the example environment file and configure your credentials:

```bash
cp .env.example .env
```

Open the `.env` file and fill in your PostgreSQL credentials and Google API key:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_db_name
DB_USER=your_username
DB_PASSWORD=your_password
GOOGLE_API_KEY=your_google_api_key
```

### 3. Database Initialization

Ensure your PostgreSQL database (as defined in `DB_NAME`) is created. Then, populate the database with mock products and reviews by running the data insertion script:

```bash
uv run python data_insertion_script.py
```
This script will automatically create the necessary `products` and `reviews` tables and insert ~100 sample products along with reviews.

### 4. Run the Application

You can interact with the AI Shopping Agent in two ways:

#### Option A: Run the Streamlit Web Interface (Recommended)
This starts the sleek, modern dark-themed chat UI where you can ask for product recommendations interactively.
```bash
uv run streamlit run frontend.py
```
Then open `http://localhost:8501` in your browser. *(If prompted for an email in the terminal, you can just press Enter to leave it blank.)*

#### Option B: Run the FastAPI Backend
Start the FastAPI server if you want to test the REST API endpoints:
```bash
uv run python main.py
```
The server will start on `http://0.0.0.0:8000`. You can test it interactively using the Swagger UI documentation at [http://localhost:8000/docs](http://localhost:8000/docs).
Use the `/recommend` endpoint (POST request) with a JSON body like:
```json
{
  "query": "I am looking for a phone with a good battery life under 50000"
}
```
