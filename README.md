# Langfuse Chatbot Starter

A simple Python chatbot starter project that integrates OpenAI's GPT-3.5-turbo with [Langfuse](https://langfuse.com/) for prompt tracking and observability. This project demonstrates how to send chat prompts to OpenAI, track interactions with Langfuse, and view results in your Langfuse dashboard.

## Features
- Send chat prompts to OpenAI's GPT-3.5-turbo model
- Track and observe all prompts and responses using Langfuse
- Simple CLI interface with sample prompts
- Easy setup with environment variables

## App Screenshot

Here's what the app looks like:

![App UI Screenshot](./assets/screenshot.png)

## Flow Architecture

```mermaid
flowchart TD
A["User runs main.py"] --> B["Sample prompts are defined"]
B --> C["For each prompt:"]
C --> D["Send prompt to OpenAI GPT-3.5-turbo"]
D --> E["Langfuse observes and tracks the request"]
E --> F["Receive response from OpenAI"]
F --> G["Print response to console"]
G --> H["After all prompts, flush Langfuse logs"]
H --> I["User checks Langfuse dashboard"]
```

## Requirements
- Python 3.8+
- OpenAI API key
- Langfuse account and API key

## Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/nishanttomar21/langfuse-chatbot-starter.git
   cd langfuse-chatbot-starter
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the project root with the following content:
   ```env
   OPENAI_API_KEY=your_openai_api_key
   LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
   LANGFUSE_SECRET_KEY=your_langfuse_secret_key
   LANGFUSE_HOST=https://cloud.langfuse.com  # or your self-hosted URL
   ```

## Usage

Run the chatbot script:

```bash
python main.py
```

The script will send a series of sample prompts to OpenAI and print the responses. All interactions are tracked in your Langfuse dashboard.

## Project Structure

- `main.py` — Main script for running the chatbot and tracking with Langfuse
- `requirements.txt` — Python dependencies
- `assets/` — Project screenshots and images

## Environment Variables

- `OPENAI_API_KEY` — Your OpenAI API key
- `LANGFUSE_PUBLIC_KEY` — Your Langfuse public key
- `LANGFUSE_SECRET_KEY` — Your Langfuse secret key
- `LANGFUSE_HOST` — (Optional) Langfuse host URL (default: https://cloud.langfuse.com)

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
