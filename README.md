# 🚀 HackLLM Survival Kit

This is a quick demo app powered by Google's Generative AI models, built using **Streamlit**. The app allows users to interact with AI in various modes: Chatbot, Summarizer, QnA, Tutor, and Custom Prompt.

## Features

- **Chatbot**: AI-driven conversation.
- **Summarizer**: Simplify complex text into easy-to-understand summaries.
- **QnA**: AI answers your questions clearly.
- **Tutor**: AI explains concepts in simple terms.
- **Custom Prompt**: Generate AI responses based on your input.

## Requirements

Before running the app, you’ll need to install the following dependencies:

- `streamlit` — The web framework for the app.
- `google-generativeai` — To interact with Google's generative AI models.
- `python-dotenv` — To securely manage environment variables.
  
### Installation

1. **Clone the repository**:
    ```bash
    git clone https://github.com/zyzpaprika/survivalkit.git
    cd survivalkit
    ```

2. **Install the required Python packages**:
    It’s recommended to use a virtual environment for Python projects. Once you're inside the project folder, run:
    ```bash
    pip install -r requirements.txt
    ```

3. **Set up your environment variable**:
    - Create a `.env` file in the root of the project and add your **Google API key**.
    - The `.env` file should look like this:
        ```env
        GOOGLE_API_KEY=your-google-api-key-here
        ```

    **Important**: Make sure to replace `your-google-api-key-here` with your actual API key.

4. **Add `.env` to `.gitignore`**:
    The `.env` file contains sensitive information like API keys. Ensure it is ignored by Git by adding it to your `.gitignore` file:
    ```txt
    # .gitignore
    .env
    ```

## Running the App

Once everything is set up, you can run the app locally using Streamlit.

1. **Run the Streamlit app**:
    ```bash
    streamlit run app.py
    ```

2. This should open a new tab in your browser with the AI app running. You can now interact with the app by entering text or questions and choosing different modes.

## Usage

- **Select Mode**: Use the sidebar to choose between **Chatbot**, **Summarizer**, **QnA**, **Tutor**, or **Custom Prompt**.
- **Enter Text**: Type your text or question in the input box and click **Generate Response** to receive an AI-generated output.

## Contributions
Contributions are welcome! Please raise an issue for any bugs or suggestions, and feel free to submit pull requests with your changes.

