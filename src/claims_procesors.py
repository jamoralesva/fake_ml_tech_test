import logging
from typing import Callable, List, Dict
import json

from pydantic import BaseModel
import ollama
import pandas as pd

from llm_aux_prompts import InferClaimCategory, InferClaimContext, InferClaimSentiment

logger = logging.getLogger(__name__)

# Claim Procesors
def claims_clasifier_factory(
        cured_categories: List[Dict[str, str]], 
        prompt_template: str,
        model: str, 
        temp: float = 0.0,
    ) -> Callable:
    """Factory para clasificador de claims"""

    logging.info("creating claims_clasifier")

    class InferClaimCategoryBatchResult(BaseModel):
        analisis: List[InferClaimCategory]

    def claims_clasifier(chunk_texts_to_analyze: str) -> pd.DataFrame:
        prompt_rendered = prompt_template.format(
            chunk_texts_to_analyze=chunk_texts_to_analyze,
            cured_categories=json.dumps(cured_categories, ensure_ascii=False)
        )

        logging.info(f"executing claims clasifier using model: {model}")
        
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt_rendered}],
            format=InferClaimCategoryBatchResult.model_json_schema(),
            options={'temperature': temp}
        )
    
        df = pd.DataFrame(json.loads(response['message']['content'])['analisis'])
        df.set_index("ID")
        return df
    return claims_clasifier

def claims_sentiment_analyzer_factory(
        prompt_template: str, 
        model: str, 
        temp: float = 0.0
    ) -> Callable:
    """Factory para analizador de sentimientos de claims"""

    logging.info("creating claims sentiment analyzer")

    class InferClaimSentimentBatchResult(BaseModel):
        analisis: List[InferClaimSentiment]

    def claims_sentiment_analyzer(chunk_texts_to_analyze: str) -> pd.DataFrame:
        prompt_rendered = prompt_template.format(
            chunk_texts_to_analyze=chunk_texts_to_analyze,
        )
        
        logging.info(f"executing claims sentiment analyzer using model: {model}")
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt_rendered}],
            format=InferClaimSentimentBatchResult.model_json_schema(),
            options={'temperature': temp}
        )
    
        df = pd.DataFrame(json.loads(response['message']['content'])['analisis'])
        df.set_index("ID")
        return df
    return claims_sentiment_analyzer

def claims_context_extractor_factory(
        prompt_template: str, 
        model: str, 
        temp: float = 0.0
    ) -> Callable:
    """Extractor de contexto de claims, especificamente reference code"""

    logging.info("creating claims context extractor")
    
    class InferClaimContextBatchResult(BaseModel):
        analisis: List[InferClaimContext]


    def claims_context_extractor(chunk_texts_to_analyze: str) -> pd.DataFrame:
        prompt_rendered = prompt_template.format(
            chunk_texts_to_analyze=chunk_texts_to_analyze,
        )
        
        logging.info(f"executing claims context extractor using model: {model}")
        response = ollama.chat(
            model=model,
            messages=[{'role': 'user', 'content': prompt_rendered}],
            format=InferClaimContextBatchResult.model_json_schema(),
            options={'temperature': temp}
        )

        df = pd.DataFrame(json.loads(response['message']['content'])['analisis'])
        df.set_index("ID")
        return df
    return claims_context_extractor