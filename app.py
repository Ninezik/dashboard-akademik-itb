
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Dashboard Capaian Akademik ITB",
    page_icon="🎓",
    layout="wide"
)

# Header
st.title("Dashboard Capaian Akademik ITB")
st.caption("Visualisasi capaian akademik Institut Teknologi Bandung")

# Tableau Public URL
tableau_url = (
    "https://public.tableau.com/views/"
    "dashboard_capaian_akademik_ITB/Story1"
)

# Embed Tableau
components.html(
    f"""
    <script
        type="module"
        src="https://public.tableau.com/javascripts/api/tableau.embedding.3.latest.min.js">
    </script>

    <tableau-viz
        src="{tableau_url}"
        width="100%"
        height="1327px"
        toolbar="bottom"
        hide-tabs>
    </tableau-viz>
    """,
    height=1350,
    scrolling=True
)