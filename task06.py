from task01 import get_html, build_headers
import os
import requests

def download_images(
    url: str,
    *,
    output_dir: str = "images",
):
    soup = get_html(url)
    content = soup.find("div", id="mw-content-text") # type: ignore

    if soup is None:
        return 0
    
    os.makedirs(output_dir, exist_ok=True)

    headers = build_headers()
    count = 0

    for img in content.find_all("img"): # type: ignore
        src = img.get("src")

        if src.startswith("//"): # type: ignore
            src = f"https:{src}"

        filename = os.path.basename(src) # type: ignore
        filepath = os.path.join(output_dir, filename)

        response = requests.get(src, headers=headers) # type: ignore
        
        with open(filepath, "wb") as f:
            f.write(response.content) # type: ignore

        count += 1

    return count