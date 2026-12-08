"""TrainAway: find the best-value gym for a short stay in a Swiss city.

Entry point of the Streamlit app. Run it with:   streamlit run app.py

This file only defines the navigation (which pages exist, their titles and
icons) and then runs the page the user selected. Each page is a file in
views/ and contains only display code; the logic lives in data/, ml/ and
utils/. The problem and the approach are described in README.md.
"""

# Sources:
# st.navigation: https://docs.streamlit.io/develop/api-reference/navigation/st.navigation
# Built with Claude (Anthropic) AI assistance during development

import streamlit as st

pages = [
    st.Page("views/0_Home.py", title="Home", icon=":material/home:", default=True),
    st.Page("views/1_Find_a_Gym.py", title="Find a gym", icon=":material/search:"),
    st.Page("views/3_Compare.py", title="Compare", icon=":material/compare_arrows:"),
    st.Page("views/4_Add_a_Price.py", title="Add a price", icon=":material/add_circle:"),
    # hidden = not in the menu; you only reach it by clicking "Details" on a gym
    st.Page("views/2_Gym_Details.py", title="Gym details", icon=":material/fitness_center:",
            visibility="hidden"),
]
# A simple menu bar at the top instead of the sidebar.
st.navigation(pages, position="top").run()
