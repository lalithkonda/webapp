# Going to fetch NBA games from an API
import requests
from typing import List, Dict, Any
from datetime import datetime, timedelta
from app.config import settings
from app.logger import logger
from app.services.base_service import BaseService
from app.utils import get_date_str
from app.exceptions import ExternalAPIError
from app.models import NBA_Game
from app.cache import cache
from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type
from requests.exceptions import RequestException
from pydantic import ValidationError
from functools import lru_cache
from app.metrics import api_call_counter
from prometheus_client import Counter
from app.tracing import trace_function
from opentelemetry import trace
from opentelemetry.trace import SpanKind
from opentelemetry.instrumentation.requests import RequestsInstrumentor
import time
import random
import backoff
import httpx
from httpx import HTTPError
from app.utils import exponential_backoff_handler   