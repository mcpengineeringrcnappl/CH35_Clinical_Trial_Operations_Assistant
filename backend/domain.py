"""Chapter 35 domain computation; owned by this backend."""
import hashlib
import ipaddress
import json
import re
import statistics
import time
from collections import deque
from datetime import datetime, timezone
from urllib.parse import urlsplit
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from jsonschema import Draft202012Validator

def result(summary, facts, allowed=True, patch=None):
    return {'allowed': bool(allowed), 'summary': summary, 'facts': facts, 'proposed_patch': patch or {}}

def evaluate(record, parameters):
    data = record['data']
    deviation = abs(parameters.get('visit_day', 14) - data['scheduled_day']) > data['window_days']
    return result('Synthetic visit schedule checked against a versioned protocol window; no clinical decision.', {'study': data['study'], 'site': data['site'], 'protocol_version': data['protocol_version'], 'scheduled_day': data['scheduled_day'], 'visit_day': parameters.get('visit_day', 14), 'deviation_flag': deviation, 'task_draft': 'Coordinator review of visit window'}, patch={'deviation_review': deviation})
