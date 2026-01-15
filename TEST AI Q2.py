import streamlit as st
import json

rules_json = '''
[
  {
    "name": "Windows open → turn AC off",
    "priority": 100,
    "conditions": [
      ["windows_open", "==", true]
    ],
    "action": {
      "ac_mode": "OFF",
      "fan_speed": "LOW",
      "setpoint": null,
      "reason": "Windows are open"
    }
  }
]
'''

rules = json.loads(rules_json)
