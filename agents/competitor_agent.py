from utils.web_utils import extract_website_text

class CompetitorAgent:

    def analyze_competitors(self, competitor_urls):

        competitor_data = []

        for url in competitor_urls:
            text = extract_website_text(url)
            competitor_data.append({
                "url": url,
                "data": text
            })

        return competitor_data