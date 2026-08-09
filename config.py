import os

def get_config_dir():
    return os.path.dirname(os.path.abspath(__file__))

def load_config():
    config_dir = get_config_dir()
    return {
        'base_path': config_dir,
        'data_path': os.path.join(config_dir, 'data'),
        'cache_path': os.path.join(config_dir, 'cache')
    }

class Config:
    def __init__(self):
        self.config_data = load_config()

config = Config()