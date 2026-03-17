from pathlib import Path
import yaml


class ConfigLoader:
    def __init__(self, config_path: str = "settings.yaml"):
        self.config_path = Path(config_path)
        self.config = {}

    def load_config(self) -> dict:
        if not self.config_path.exists():
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        with open(self.config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)
        
        return self.config

    def get_filter_keywords(self) -> list:
        return self.config.get("filter_keywords", ["DEBUG", "TRACE"])
