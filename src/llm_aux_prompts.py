from pydantic import BaseModel, Field

# Entities
class InferClaimContext(BaseModel):
    ID: int = Field(description="The EXACT numeric ID that accompanies the text in the user input. It is mandatory to keep this number identical.")
    refund_reference: str = Field(description="Reference to the refund process must be a string s, if applicable. Other case puts 'N/A'.")

class InferClaimCategory(BaseModel):
    ID: int = Field(description="The EXACT numeric ID that accompanies the text in the user input. It is mandatory to keep this number identical.")
    category: str = Field(description="Final category assigned.")

class InferClaimSentiment(BaseModel):
    ID: int = Field(description="The EXACT numeric ID that accompanies the text in the user input. It is mandatory to keep this number identical.")
    sentiment: float = Field(description="Sentiment score from 0 (negative) to 1 (positive).")

# Curated Claim Categories
cured_categories = [
    {
        'category': 'Problems with medical services',
        'description': 'Includes requests for appointments for medical services, such as dental check-ups, medical care, insurance renewals, and problems downloading insurance documents. Excludes requests for refunds or help scheduling dentist appointments that are not related to medical services.'
    },
    {
        'category': 'Accidents',
        'description': 'Includes requests to report accidents and confirmation of the steps to follow for a dentist appointment. Excludes requests for refunds or help scheduling dentist appointments that are not related to accidents.'
    },
    {
        'category': 'Problems with documents',
        'description': 'Includes requests for problems downloading insurance documents and other related documents. Excludes requests for money refreshes or help scheduling dentist appointments that are not related to document issues.'
    },
    {
        'category': 'Assistance Requests',
        'description': 'Includes general requests for help downloading documents, scheduling dentist appointments, or resolving insurance issues. Excludes specific requests for money refreshes or medical service issues that are not related to assistance requests.'
    },
    {
        'category': 'Service Appointments',
        'description': 'Includes requests for booking services, such as dentist appointments, medical care, and insurance renewals. Excludes general requests for help or document issues that are not related to service appointments.'
    },
    {
        'category': 'Money Refresh Issues',
        'description': 'Includes only requests for money refreshes, excluding other requests related to medical services, accidents, document issues, or assistance requests.'
    }
]

# Prompts

prompt_claim_clasifier = """Analyze this block of WhatsApp text messages from registered customer interactions in section Help/Claims.
For each message, extract a concise abstract conceptual category. Cured categories to use for classification:
{cured_categories}

Texts to analyze:
{chunk_texts_to_analyze}
"""

prompt_claim_context_extractor = """You are a clinical and deterministic data extractor. Your sole task is to search for and extract specific reference or ref codes within the text provided.

STRICT EXTRACTION RULES:
1. The code must exactly follow this format: TWO letters (uppercase) immediately followed by FIVE numbers. Valid example: AB12345, KY00123.
2. If the document does NOT contain any code that exactly meets this rule, you must respond strictly with the value null. Do not make things up, do not approximate, do not imagine.

Texts to analyze:
{chunk_texts_to_analyze}
"""

prompt_claim_sentiment_analyzer = """Analyze the sentiment of this block of WhatsApp text messages from registered customer interactions in section Help/Claims.
For each message, assign a sentiment score from 0 (negative sentiment) to 1 (positive sentiment). 

Restrictions:
- Sentiment score never can be negative.
- Sentiment score never can be more than 1.

Texts to analyze:
{chunk_texts_to_analyze}
"""