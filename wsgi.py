import sys
import os

# Add your project directory to the sys.path
path = '/home/yourusername/yourprojectname'
if path not in sys.path:
    sys.path.append(path)

# Set environment variables if needed
# os.environ['BINANCE_API_KEY'] = '...'

from app import app as application
