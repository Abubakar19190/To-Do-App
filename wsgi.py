import sys
import os

# Path to your project directory
path = '/home/abbakr/mysite'
if path not in sys.path:
    sys.path.append(path)

# Import your Flask app object
from app import app as application
