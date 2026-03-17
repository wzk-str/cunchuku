from pathlib import Path
from typing import Dict, Any, List

import yaml


class ConfigLoader:
    def __init__(self, config_path: Path = None):
        if config_path is None:
            config_path = Path("settings.yaml")
        self.config_path = config_path
        self.config: Dict[str, Any] = {}

    def load(self) -> Dict[str, Any]:
        if not self.config_path.exists():
            raise FileNotFoundError(
                f"配置文件不存在: {self.config_path.absolute()}"
            )

        with open(self.config_path, "r", encoding="utf-8") as f:
            self.config = yaml.safe_load(f)

        if self.config is None:
            self.config = {}

        self._validate()
        return self.config

    def _validate(self) -> None:
        if "filter_keywords" not in self.config:
            self.config["filter_keywords"] = ["DEBUG", "TRACE"]

        if not isinstance(self.config["filter_keywords"], list):
            raise ValueError("filter_keywords 必须是列表类型")

    def get_filter_keywords(self) -> List[str]:
        return self.config.get("filter_keywords", ["DEBUG", "TRACE"])

    def get_input_dir(self) -> Path:
        return Path("./logs/raw_data/")

    def get_output_dir(self) -> Path:
        return Path("./logs/archived_clean/")
