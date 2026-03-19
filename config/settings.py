"""
Configuracoes centrais do projeto.
Todas as constantes, caminhos e hiperparametros ficam aqui para facilitar manutencao.
"""
from pathlib import Path
from datetime import datetime

# === CAMINHOS DO PROJETO ===
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
LABELED_DIR = DATA_DIR / "labeled"
SPLITS_DIR = DATA_DIR / "splits"
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
FIGURES_DIR = OUTPUTS_DIR / "figures"
TABLES_DIR = OUTPUTS_DIR / "tables"

# === PARAMETROS DE COLETA ===
KEYWORDS = [
    "Galaxy S25", "Samsung Galaxy S25", "S25", "S25 Ultra", "Galaxy S25 Ultra",
    "S25+", "Galaxy S25+", "#GalaxyS25", "#SamsungGalaxyS25"
]
# Periodo de analise: novembro 2024 a marco 2025
DATE_START = datetime(2024, 11, 1)
DATE_END = datetime(2025, 3, 31)
LANGUAGE = "pt"  # Apenas comentarios em portugues

# Subreddits brasileiros relevantes
SUBREDDITS = [
    "brasil", "cellbits", "samsunggalaxy", "smartphones",
    "BrasilTech", "tecnologia"
]

# === FASES DO LANCAMENTO ===
# Essas datas sao usadas para segmentar a analise temporal
PHASES = {
    "pre_lancamento": (datetime(2024, 11, 1), datetime(2025, 1, 21)),   # Antes do anuncio
    "lancamento": (datetime(2025, 1, 22), datetime(2025, 2, 14)),       # Anuncio ate chegada ao mercado
    "pos_lancamento": (datetime(2025, 2, 15), datetime(2025, 3, 31))    # Pos-lancamento
}

# === PARAMETROS DE PRE-PROCESSAMENTO ===
MIN_TEXT_LENGTH = 10          # Minimo de caracteres apos limpeza
MAX_TEXT_LENGTH = 512         # Maximo de tokens para o BERT
REMOVE_URLS = True
REMOVE_MENTIONS = True
REMOVE_HASHTAGS_SYMBOLS = True  # Remove o # mas mantem o texto da hashtag
REMOVE_EMOJIS = True
REMOVE_PUNCTUATION = True
REMOVE_SPECIAL_CHARS = True
APPLY_LOWERCASE = True
REMOVE_STOPWORDS = True
APPLY_LEMMATIZATION = True

# === PARAMETROS DO MODELO ===
MODEL_NAME = "neuralmind/bert-base-portuguese-cased"  # BERTimbau
NUM_LABELS = 3  # positivo, negativo, neutro
LABEL_MAP = {0: "negativo", 1: "neutro", 2: "positivo"}
REVERSE_LABEL_MAP = {"negativo": 0, "neutro": 1, "positivo": 2}

# Hiperparametros de fine-tuning
LEARNING_RATE = 2e-5
BATCH_SIZE = 16
NUM_EPOCHS = 4
WARMUP_RATIO = 0.1
WEIGHT_DECAY = 0.01
MAX_SEQ_LENGTH = 128
TRAIN_SPLIT = 0.8
VAL_SPLIT = 0.1
TEST_SPLIT = 0.1

# === SEED PARA REPRODUTIBILIDADE ===
RANDOM_SEED = 42
