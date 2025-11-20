import streamlit as st
import os
import json

BASE_DIR = os.path.dirname(__file__)
STATE_FILE = os.path.join(BASE_DIR, 'campaign_state.json')

DEFAULT_STATE = {
    'supportersCount': 124,
    'totalPledged': 5200,
    'comments': [
        {'name': 'Alex', 'text': 'Looks great — excited!'},
        {'name': 'Sam', 'text': 'Can’t wait to receive mine.'}
    ]
}


def load_state():
    try:
        if os.path.exists(STATE_FILE):
            with open(STATE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception:
        pass
    return DEFAULT_STATE.copy()


def save_state(state):
    try:
        with open(STATE_FILE, 'w', encoding='utf-8') as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
    except Exception as e:
        st.error(f'Could not save state: {e}')


def add_support(amount):
    state = load_state()
    try:
        amount = int(amount)
        if amount < 1:
            st.warning('Amount must be at least 1')
            return state
    except Exception:
        st.warning('Invalid amount')
        return state

    state['supportersCount'] = state.get('supportersCount', 0) + 1
    state['totalPledged'] = state.get('totalPledged', 0) + amount
    save_state(state)
    return state


def add_comment(name, text):
    state = load_state()
    if not text:
        return state
    state.setdefault('comments', []).append({'name': name or 'Anonymous', 'text': text})
    save_state(state)
    return state


def main():
    st.set_page_config(page_title='Product Promo — Campaign', layout='wide')
    st.title('Your Product')

    state = load_state()

    left, right = st.columns([2, 1])

    # Left column: video + details
    with left:
        st.subheader('Promo Video')
        video_path = os.path.join(BASE_DIR, 'WhatsApp Video 2025-11-20 at 15.22.41.mp4')
        if os.path.exists(video_path):
            st.video(video_path)
        else:
            st.info('No local video found at: \n`WhatsApp Video 2025-11-20 at 15.22.41.mp4`')
            uploaded = st.file_uploader('Or upload a video file to preview', type=['mp4', 'mov', 'webm'])
            if uploaded is not None:
                st.video(uploaded)

        st.markdown('---')
        st.header('About the product')
        st.write('Write a short paragraph introducing your product, its purpose, and key features. Add images or more sections below as needed.')
        st.subheader('More details')
        st.write('Longer description and any stretch goals, timeline or technical details go here.')

    # Right column: pledge panel
    with right:
        st.subheader('Support this project')
        st.metric('Supported', state.get('supportersCount', 0))
        st.metric('Pledged', f"${state.get('totalPledged', 0):,}")

        st.write('Choose an amount or enter a custom pledge')
        presets = [10, 25, 50]
        preset_cols = st.columns(len(presets))
        for i, amt in enumerate(presets):
            if preset_cols[i].button(f'${amt}'):
                state = add_support(amt)
                st.experimental_rerun()

        custom = st.number_input('Custom amount', min_value=1, value=10)
        if st.button('Support this project'):
            state = add_support(custom)
            st.success(f'Thanks for supporting with ${int(custom)}!')
            st.experimental_rerun()

    st.markdown('---')

    # Comments section
    st.header('Supporter comments')
    comments = state.get('comments', [])
    if comments:
        for c in reversed(comments):
            st.write(f"**{c.get('name','Anonymous')}**")
            st.write(c.get('text'))
            st.write('---')
    else:
        st.write('No comments yet — be the first!')

    with st.form('comment_form'):
        name = st.text_input('Your name')
        text = st.text_area('Your comment')
        submitted = st.form_submit_button('Add comment')
        if submitted:
            add_comment(name, text)
            st.success('Comment added')
            st.experimental_rerun()


if __name__ == '__main__':
    main()
