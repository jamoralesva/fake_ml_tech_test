import logging
import json
import os
from functools import reduce
from typing import Callable, List, Generator

import pandas as pd

logger = logging.getLogger(__name__)

# Funciones de ayuda
def chunker(claims: pd.DataFrame, chunk_size: int = 1000) -> Generator:
    """Generador que divide un DataFrame en bloques."""
    for i in range(0, len(claims), chunk_size):
        # TODO: iloc es eficiente con dataset masivos
        chunk = claims.iloc[i : i + chunk_size]
        chunk_df = (
            chunk.reset_index()
                .rename(
                    columns={
                        "index": "ID",
                        "whatsapp_input_text_branch_458_745_785": "text",
                    }
                )
        )
        yield json.dumps(
            chunk_df.to_dict(orient="records")
        ), chunk_df


def dispatch_and_merge_claims_procesors(
        claims: pd.DataFrame, 
        claims_processors: List[Callable]
    ) -> pd.DataFrame:
    """Despacha los chunks de texto a los Claim Procesors y luego mezcla los resultados"""
    chuncks_processed = []  
    logger.info("dispatch claim procesors")
    
    for chunk, chunk_df in chunker(claims, chunk_size=10):
        # TODO: esto deberían ser llamados en paralelo, pero por simplicidad los llamamos secuencialmente
        to_merge = [chunk_df]
        logger.info(f"procesing chunk: {chunk}")
        for claims_processor in claims_processors:
            logger.info(f"executing claims processor: {claims_processor.__name__}")
            to_merge.append(
                claims_processor(chunk)
            )
        logger.info("merge claim procesors responses...")
        df_partial= reduce(
            lambda left, right: pd.merge(left, right, on="ID", how="inner"),
            to_merge,
        )
        chuncks_processed.append(df_partial)

    return pd.concat(chuncks_processed)


# cargar datos en batch

def full_path_of(filename):
    logger.info(f"current wd: {os.getcwd()}")
    return os.path.join("DB_exam", filename)

