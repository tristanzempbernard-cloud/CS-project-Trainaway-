"""TrainAway: find the best-value gym for a short stay in a Swiss city.

Entry point of the Streamlit app. Run it with:   streamlit run app.py

This file only defines the navigation (which pages exist, their titles and
icons) and then runs the page the user selected. Each page is a file in
views/ and contains only display code; the logic lives in data/, ml/ and
utils/ (same separation as the previous year's project we studied).

Problem
    Travellers, exchange students and interns staying a few days or weeks in
    one of the ten biggest Swiss cities want to keep training. Prices are scattered
    across dozens of websites in different formats (day pass, 10-entry card,
    monthly, annual), so people overpay or pick a gym that lacks what they
    need. TrainAway answers: "Which gym, and which access option, gives me
    what I need at the lowest total cost for my stay?" and "Is this gym's
    price fair for what it offers?"
"""

# AI note: code drafted with Claude (Anthropic, claude.ai), 4-6 Dec 2026,
# from our project proposal and prompts.
# Sources:
# st.navigation: https://docs.streamlit.io/develop/api-reference/navigation/st.navigation

import streamlit as st

pages = [
    st.Page("views/0_Home.py", title="Home", icon=":material/home:", default=True),
    st.Page("views/1_Find_a_Gym.py", title="Find a gym", icon=":material/search:"),
    st.Page("views/3_Compare.py", title="Compare", icon=":material/compare_arrows:"),
    st.Page("views/4_Add_a_Price.py", title="Add a price", icon=":material/add_circle:"),
    # Not in the menu on purpose (like last year's Trail Detail page): it opens
    # from a gym card, so the user never lands on an empty details page.
    st.Page("views/2_Gym_Details.py", title="Gym details", icon=":material/fitness_center:",
            visibility="hidden"),
]
# A simple menu bar at the top instead of the sidebar.
st.navigation(pages, position="top").run()
