"""
Streamlit Post Message component
"""

import os
import json
import time

import streamlit as st
from streamlit_javascript import st_javascript


def streamlit_post_message2(
    action: dict, sleep_time: float = 1.0,  reqid: str = ""
) -> dict:

    # JavaScript code is loaded from file
    js_code_path = os.path.join(os.path.dirname(__file__), "listener2.js")
    with open(js_code_path, "r", encoding="utf-8") as f:
        js_code = f.read()

    # Execute the JavaScript code
    if f"listener{reqid}" not in st.session_state:
        action["requestId"] = reqid
        sAction = json.dumps(action)
        st_javascript(js_code.replace("{ACTION}", 'window.parent.parent.postMessage('+sAction+',"*")').replace("{REQID}", reqid))
        st.session_state[f"listener"+reqid] = True

    if f"get_message_code{reqid}" not in st.session_state:
        st.session_state[f"get_message_code{reqid}"] = f"window.parent.externalMessage{reqid};"

    payload: dict | int = st_javascript(st.session_state[f"get_message_code{reqid}"])

    if payload == 0:
        time.sleep(sleep_time)

        # Need to perform this "trick" to force an update in the component.
        # Otherwise, the correct value of externalMessage won't be retrieved.
        if st.session_state[f"get_message_code{reqid}"] == f"window.parent.externalMessage{reqid};":
            st.session_state[f"get_message_code{reqid}"] = f"window.parent.externalMessage{reqid}; "
        else:
            st.session_state[f"get_message_code{reqid}"] = f"window.parent.externalMessage{reqid};"

        st.rerun()
        # return {}  # Needed by mypy

    else:
        if not isinstance(payload, dict):
            raise TypeError("Payload must be a dictionary")
        return payload

def streamlit_post_message2_cleanup(
            reqid: str = ""
) -> dict:
        del st.session_state[f"listener"+reqid]
        del st.session_state[f"get_message_code{reqid}"]

from random import randint
def next_request() -> str:
    return str(int(time.time()))
    # return str(randint(1,4))