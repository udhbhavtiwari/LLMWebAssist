import trafilatura
import pyperclip

def extract_article(url: str):
    rawData = trafilatura.fetch_url(url)
    if not rawData:
        raise ValueError(f"Error: Data can't be extracted; Source: {url}")

    dataExracted = trafilatura.extract(rawData, output_format="markdown", include_links=False)
    if not dataExracted:
        raise ValueError("No readable data found!")

    return f"# Source Content\n**URL:**{url}\n\nContent:\n{dataExracted}"

if __name__ == "__main__":
    userInputUrl = input("Paste the source url :")
    text = extract_article(userInputUrl)
    pyperclip.copy(text)
    print("\n---Copied to your clipboard ---\n\n" +text[:500]+"\n...truncated.")