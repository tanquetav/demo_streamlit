import streamlit as st
from streamlit_post_message.streamlit_post_message import streamlit_post_message
from streamlit_post_message.streamlit_post_message2 import streamlit_post_message2, next_request, \
    streamlit_post_message2_cleanup
from streamlit_javascript import st_javascript
# https://github.com/GitMarco27/streamlit_post_message

# st.title('Sample')
if __name__ == "__main__":
    if "doGetAllTemplates" not in st.session_state:
        st.session_state.doGetAllTemplates = None
    if "sendJson" not in st.session_state:
        st.session_state.sendJson = None

    st.set_page_config(layout="wide", page_title="Streamlit Post Message Demo")
    if st.button('sendJson'):
        st.session_state.sendJson = next_request()
    if st.session_state.sendJson is not None:
        reqid = st.session_state.sendJson
        payload = streamlit_post_message2(
            action={"type":"fillParams", "payload":{
  "municipio": "São Paulo",
  "zona_analisada": "ZEU",
  "area_m2": 1000.0,
  "PU_C.A._max": "4.0",
  "PU_C.A._base": "1.0",
  "PU_area_construida_max": "4000.0",
  "PU_area_construida_base": "1000.0",
  "PU_T.O.": "0.7",
  "PU_taxa_permeabilidade": "0.25",
  "PU_quota_ambiental": "0,23 a 0,45 (depende do PA; mais comum é 0,37)",
  "PU_recuo_frontal": "3.0",
  "PU_recuo_lateral": "3.0",
  "PU_recuo_fundo": "3.0",
  "PU_gabarito": "NA (não aplicável)",
  "PU_pavimentos_max": "NA (não aplicável)"
}},sleep_time=1.0,reqid=reqid)
        with st.expander("Payload received from parent window: ", expanded=True):
            st.info(payload)
        if st.button('clear'):
            streamlit_post_message2_cleanup(reqid=reqid)
            st.session_state.sendJson = None

    if st.button('getAllTemplates'):
        st.session_state.doGetAllTemplates = next_request()
    if st.session_state.doGetAllTemplates is not None:
        reqid = st.session_state.doGetAllTemplates
        payload = streamlit_post_message2(
                                          action={"type":"getalltemplates"},sleep_time=1.0,reqid=reqid)
        with st.expander("Payload received from parent window: ", expanded=True):
            st.info(payload)
        if st.button('clear'):
            streamlit_post_message2_cleanup(reqid=reqid)
            st.session_state.doGetAllTemplates = None
    if st.button('tst'):
        payload = streamlit_post_message2(
            action={"type": "fillParams", "payload":{"totalPages":2}}, sleep_time=1.0, reqid=reqid)
#
# if st.button('getTemplateById'):
#     pass
#
#
# if st.button('createTemplate'):
#     pass
#
# if st.button('patchTemplate'):
#     pass
#
# if st.button('deleteTemplate'):
#     pass
