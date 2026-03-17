from pathlib import Path
from typing import List, Dict, Any
import yaml


class ConfigLoader:
    def __init__(self, config_path: str = "settings.yaml"):
        self._config_path = Path(config_path)
        self._config: Dict[str, Any] = {}
    
    def load(self) -> Dict[str, Any]:
        if not self._config_path.exists():
            raise FileNotFoundError(
                f"Configuration file '{self._config_path}' not found. "
                "Please create a settings.yaml file."
            )
        
        with open(self._config_path, 'r', encoding='utf-8') as f:
            self._config = yaml.safe_load(f)
        
        self._validate_config()
        return self._config
    
    def _validate_config(self) -> None:
        required_keys = ['input_dir', 'output_dir', 'filter_keywords']
        for key in required_keys:
            if key not in self._config:
                raise ValueError(f"Missing required configuration key: {key}")
        
        if not isinstance(self._config['filter_keywords'], list):
            raise ValueError("filter_keywords must be a list")
    
    @property
    def input_dir(self) -> Path:
        return Path(self._config['input_dir'])
    
    @property
    def output_dir(self) -> Path:
        return Path(self._config['output_dir'])
    
    @property
    def filter_keywords(self) -> List[str]:
        return self._config['filter_keywords']
    
    @property
    def file_extensions(self) -> List[str]:
        return self._config.get('file_extensions', ['.log', '.txt'])
    
    @property
    def protected_files(self) -> List[str]:
        return self._config.get('protected_files', ['system_lock.dat'])
