from utils.web_utils import extract_website_text

class ResearchAgent:

    def analyze_company(self, company_url):
        company_text = extract_website_text(company_url)

        return {
            "company_data": company_text
        }