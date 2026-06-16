# En este archivo se implementa el workflow.
# Los pasos del workflow se implementan en funciones, y luego se llaman en la función main().
# 1. Recuperar los claims de la base de datos.
# 2. Clasificación de claims
# 3. Analisis de sentimiento
# 4. Extracción de entidades
# 5. Guardar los resultados en la base de datos.
# 6. Construcción Pareto

import logging
import pandas as pd
from functools import partial

from llm_aux_prompts import (
    cured_categories,
    prompt_claim_clasifier,
    prompt_claim_context_extractor,
    prompt_claim_sentiment_analyzer
)

from claims_procesors import (
    claims_clasifier_factory,
    claims_sentiment_analyzer_factory,
    claims_context_extractor_factory

)
from core import full_path_of, dispatch_and_merge_claims_procesors

from reports import pareto

# configuración logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s",
    handlers=[
        logging.FileHandler("pipeline_ejecucion.log"), 
        logging.StreamHandler(),
    ],
)


def main():
    """workflow"""

    model = 'llama3.2:3b'
    save_pareto_path = 'pareto.png'

    claims_processors=[
        claims_clasifier_factory(cured_categories, prompt_claim_clasifier, model),
        claims_sentiment_analyzer_factory(prompt_claim_sentiment_analyzer, model),
        claims_context_extractor_factory(prompt_claim_context_extractor, model)
    ]

    # 1. Recuperar los claims de la base de datos.
    claims = pd.read_excel(
        full_path_of("claims.xlsx")
    )
    
    # 2,3,4 process claims
    claims_enriched = dispatch_and_merge_claims_procesors(
        claims=claims, 
        claims_processors=claims_processors
    )
    
    # save pareto
    pareto(
        result=claims_enriched, 
        save_path=save_pareto_path
    )


if __name__ == "__main__":
    main()
