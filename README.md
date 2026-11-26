# *LLM-Web-Assist*
Lightweight CLI tool that converts web articles, video and short-form content into token efficient Markdown for LLM prompts and context.

## Features : 
  1. Allows access to websites with cluttered and hard to extract form factors.
  2. Reduces the Token usage of LLM models by removing extras such as ads, boilerplate HTML, navbars, and more.
  3. Gives access to video based metadata without heavy mp4 downloads.

## Stack used : 
python 3.14, Trafilatura, pyperclip.

## Installation : 
  ```
  git clone https://github.com/udhbhavtiwari/LLMWebAssist.git
  cd LLMWebAssist
  python -m venv venv
  venv\Scripts\activate #On macOS/Linux: source venv/bin/activate
  pip install -r requirements.txt
  ```
## Roadmap :
  - [ ] Video extraction and others 
  - [ ] Tokens counter
  - [ ] Multiple urls
  - [ ] Option for proxy url usage
