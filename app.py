"""TrainAway helps you find the best-value gym for a short stay in a Swiss city.

This is where the Streamlit app starts. Launch it with:   streamlit run app.py

The script only sets up the navigation (the available pages with their titles
and icons) and then loads whichever page the user picked. Every view sits in
views/ as its own file and holds display code only; all logic lives in data/,
ml/ and utils/. README.md explains what the project tackles and how it works.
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
    # hidden means the page won't show up in the menu; visitors can only reach
    # it through "Details" on a gym
    st.Page("views/2_Gym_Details.py", title="Gym details", icon=":material/fitness_center:",
            visibility="hidden"),
]
# A simple menu bar at the top instead of the sidebar.
st.navigation(pages, position="top").run()
