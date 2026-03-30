from flask import Flask

app = Flask(__name__)

# Import configurations
from .config import Config

# Set configuration from Config class
app.config.from_object(Config)

if __name__ == '__main__':
    app.run(port=5000)