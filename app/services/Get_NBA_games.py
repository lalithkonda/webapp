# Going to fetch NBA games from an API
import requests
from typing import List, Dict, Any
from datetime import datetime, timedelta
from app.config import settings
import logging
from common.BaseTask import BaseTask