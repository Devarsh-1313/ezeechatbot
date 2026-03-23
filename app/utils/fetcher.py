import requests
from bs4 import BeautifulSoup


def fetch_content(request):
    content = ""

    # TEXT
    if request.text:
        return request.text

    # URL
    if request.url:
        try:
            res = requests.get(request.url, timeout=10)

            soup = BeautifulSoup(res.text, "html.parser")

            # remove noise
            for tag in soup(["script", "style", "noscript"]):
                tag.extract()

            text = soup.get_text(separator=" ")

            # clean text
            content = " ".join(text.split())

            return content

        except Exception as e:
            raise Exception(f"URL fetch failed: {str(e)}")

    return content