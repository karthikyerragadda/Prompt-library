# Legal Prompt Engineering Library

A structured library of engineered prompts for legal document analysis, 
with a built-in evaluation system powered by Claude API and Streamlit.

## Prompts Included
- **Plain English Summary** - Summarizes legal docs in simple language
- **Key Clause Extractor** - Extracts deadlines, obligations and penalties
- **Risk Identifier** - Identifies and rates risks in contracts
- **Party Obligations** - Lists what each party must do
- **Contract Generator** - Generates contracts from plain descriptions

## Features
- Try individual prompts against any legal text
- Evaluate all prompts at once with keyword-based scoring
- View system prompts to understand prompt design decisions

## Tech Stack
- Python
- Anthropic Claude API
- Streamlit
- Pandas

## Setup
1. Clone the repo
2. Create a virtual environment and install dependencies:
   pip install anthropic streamlit python-dotenv pandas
3. Add your Anthropic API key to a .env file:
   ANTHROPIC_API_KEY=your_key_here
4. Run the app:
   streamlit run app.py 
