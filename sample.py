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

    st.set_page_config(layout="wide", page_title="Streamlit Post Message Demo")

    arg01 = st.text_input('Arg01')
    arg02 = st.text_input('Arg02')

    if st.button('getAllTemplates'):
        st.session_state.doGetAllTemplates = next_request()
    if st.session_state.doGetAllTemplates is not None:
        reqid = st.session_state.doGetAllTemplates
        payload = streamlit_post_message2(
                                          action={"type":"getAllTemplates"},sleep_time=1.0,reqid=reqid)
        with st.expander("Payload received from parent window: ", expanded=True):
            st.info(payload)
        if st.button('clear'):
            streamlit_post_message2_cleanup(reqid=reqid)
            st.session_state.doGetAllTemplates = None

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
