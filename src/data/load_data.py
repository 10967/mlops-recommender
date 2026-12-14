
import pandas as pd
import yaml
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_config(config_path="configs/config.yaml"):
    """Charge la configuration YAML."""
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_ratings(config):
    """Charge le dataset MovieLens."""

    input_path = config["data"]["raw_path"]

    logger.info("Chargement des données...")

    df = pd.read_csv(
        input_path,
        sep="::",
        names=["user_id", "movie_id", "rating", "timestamp"],
        engine="python"
    )

    logger.info(f"Dataset chargé : {len(df)} ratings")
    logger.info(f"Users : {df['user_id'].nunique()}")
    logger.info(f"Films : {df['movie_id'].nunique()}")

    return df


def preprocess(df, config):
    """Nettoyage et normalisation."""

    logger.info("Début du preprocessing...")

    # Suppression des doublons utilisateur-film
    df = df.drop_duplicates(
        subset=["user_id", "movie_id"]
    ).copy()

    # Normalisation des ratings entre 0 et 1
    df["rating_normalized"] = df["rating"] / 5.0

    # Création du dossier de destination
    output_path = Path(config["data"]["processed_path"])
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Sauvegarde
    df.to_csv(output_path, index=False)

    logger.info(f"Données sauvegardées : {output_path}")
    logger.info(f"Nombre de ratings après nettoyage : {len(df)}")

    return df


if __name__ == "__main__":

    config = load_config()

    df = load_ratings(config)

    df = preprocess(df, config)

    logger.info("Preprocessing terminé avec succès.")
