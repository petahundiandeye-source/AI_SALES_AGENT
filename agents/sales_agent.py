import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class SalesStrategyAgent:

    def generate_report(
        self,
        product_name,
        category,
        value_prop,
        target_customer,
        company_data,
        competitor_data
    ):

        # Clean and format competitor data for prompt
        formatted_competitors = ""
        for comp in competitor_data:
            formatted_competitors += f"\nURL: {comp.get('url')}\nData: {comp.get('data')}\n"

        # Build prompt
        prompt = f"""
You are an enterprise sales research assistant.

Your task is to generate a PROFESSIONAL, CONCISE ONE-PAGE SALES INTELLIGENCE REPORT.

-------------------------
PRODUCT INFORMATION
-------------------------
Product Name: {product_name}
Category: {category}
Value Proposition: {value_prop}
Target Customer: {target_customer}

-------------------------
COMPANY RESEARCH
-------------------------
{company_data}

-------------------------
COMPETITOR RESEARCH
-------------------------
{formatted_competitors}

-------------------------
INSTRUCTIONS
-------------------------
Generate a structured report with the following sections:

1. Company Strategy
- Summarize key initiatives, technology focus, and strategic direction
- Include insights from hiring trends, press releases, or messaging

2. Competitor Mentions
- Identify overlap with competitors
- Highlight competitive threats or positioning

3. Leadership Insights
- Mention relevant executives or roles (e.g., CDO, CTO)
- Include inferred priorities based on company direction

4. Product / Strategy Alignment
- Explain how our product fits their needs
- Connect value proposition to company strategy

5. Key Insights & Recommendations
- Provide actionable talking points for a sales rep

6. Relevant Article Links
- If no real links available, simulate realistic placeholders

-------------------------
FORMAT RULES
-------------------------
- Keep it concise (1 page style)
- Use bullet points where appropriate
- Be professional and sales-focused
- Do NOT include irrelevant conversation
"""

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a senior enterprise sales intelligence analyst."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:
            return f"""
⚠️ API Error Occurred

Details:
{str(e)}

Possible Fix:
- Check OpenAI billing/quota
- Verify API key in .env
- Ensure internet connection is active
"""