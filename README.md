# Gen-AI
Akil's Gen AI repository

# 📧 Cold Email Generator

A comprehensive GenAI tool designed to automate the creation of personalized cold emails for job applications and client outreach. This application scrapes job descriptions from URLs, matches them with relevant portfolio links from a vector database, and generates tailored emails using the **Llama 3.1** model (via Groq).

## 🚀 Features

-   **Job Description Extraction:** Automatically scrapes and cleans text from job posting URLs (e.g., AmbitionBox, Trabajo).
-   **Portfolio Matching:** Uses a Vector Database (ChromaDB) to semantically match job requirements with your specific portfolio case studies/links.
-   **Cold Email Generation:** Generates professional, persuasive emails using LLMs.
-   **Interactive UI:** Built with Streamlit for an easy-to-use interface.
-   **Fast Inference:** Powered by Groq's LPU inference engine for near-instant results.

## 🛠️ Tech Stack

-   **Frontend:** Streamlit
-   **LLM Orchestration:** LangChain
-   **Model:** Llama 3.1 (70B) via Groq API
-   **Database:** ChromaDB (Vector Store)
-   **Data Processing:** Pandas, BeautifulSoup4
-   **Language:** Python 3.11

## 📂 Project Structure

```bash
GEN-AI/
├── .env                       # API keys (Not uploaded to GitHub)
├── .gitignore                 # Files to ignore
├── requirements.txt           # Python dependencies
├── venv/                      # Virtual Environment
└── email_generation_tool/
    ├── app/
    │   ├── main.py            # Streamlit Application (Entry Point)
    │   ├── chains.py          # LangChain Logic & Prompts
    │   ├── portfolio.py       # Vector Database Management
    │   └── utils.py           # Text Cleaning Utilities
    ├── vectorstore/           # ChromaDB Storage Files
    └── resources/
        └── ai_tech_resources.csv # CSV Data for Portfolio
````

## ⚙️ Setup & Installation

**Prerequisite:** Ensure you have Python 3.10 or 3.11 installed. (Note: Python 3.14 is currently unstable for ChromaDB).

1.  **Clone the Repository**

    ```bash
    git clone [Github repository url]
    cd cold-email-generator
    ```

2.  **Create a Virtual Environment**

    ```bash
    python3.11 -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

4.  **Set Up Environment Variables**
    Create a file named `.env` in the root directory and add your Groq API key:

    ```ini
    GROQ_API_KEY=gsk_your_api_key_here
    ```

## ▶️ Usage

1.  Ensure your virtual environment is active.
2.  Run the Streamlit application:
    ```bash
    streamlit run email_generation_tool/app/main.py
    ```
3.  The app will open in your browser at `http://localhost:8501`.
4.  Paste a job URL (e.g., from a career page) and click **Submit**.

## 🧠 How It Works

1.  **Input:** User provides a URL.
2.  **Scrape:** `WebBaseLoader` extracts text from the website.
3.  **Extract:** The LLM extracts key job requirements (Role, Skills, Experience).
4.  **Query:** The app queries ChromaDB to find the 2 most relevant portfolio links based on the extracted skills.
5.  **Generate:** The LLM writes a personalized email combining the job needs with the matched portfolio work.

## 🐛 Troubleshooting

  * **`ModuleNotFoundError`**: Ensure you activated the virtual environment (`source venv/bin/activate`) before running the app.
  * **`PydanticImportError`**: This usually happens if using Python 3.14. Please switch to Python 3.11.
  * **Blank Page in Streamlit**: Check the terminal for error logs. The app handles exceptions, but critical startup errors appear in the console.

## 🤝 Contributing

Contributions are welcome\! Please fork the repository and submit a pull request.

```

<!-- summary of commands -->
git clone https://github.com/yourusername/GEN-AI.git
cd GEN-AI
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
# (Then create your .env file manually and have groq api key in it)
streamlit run email_generation_tool/app/main.py