
import os
import sys
import base64
import html
import requests
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from pathlib import Path

# ==================================================
# PROJECT CONFIGURATION
# ==================================================

PROJECT_PATH = Path(__file__).resolve().parent.parent
AUTOMATION_PATH = PROJECT_PATH / "automation"
ASSETS_PATH = PROJECT_PATH / "dashboard" / "assets"

sys.path.insert(0, str(AUTOMATION_PATH))

from initialize_project import initialize_project

st.set_page_config(
    page_title="Football Scout",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# LOAD PROJECT
# ==================================================

@st.cache_resource(show_spinner=False)
def load_project():
    return initialize_project()

with st.spinner("Initializing Football Analytics Engine..."):
    project = load_project()

engine = project["engine"]
df = project["football_df"]

# ==================================================
# BACKGROUND AND THEME
# ==================================================

background_css = ""

for extension in [".jpg", ".jpeg", ".png", ".webp"]:

    image_path = ASSETS_PATH / ("stadium" + extension)

    if image_path.exists():

        encoded = base64.b64encode(
            image_path.read_bytes()
        ).decode()

        mime = {
            ".jpg": "jpeg",
            ".jpeg": "jpeg",
            ".png": "png",
            ".webp": "webp"
        }[extension]

        background_css = f"""
        background-image:
            linear-gradient(
                rgba(5,18,33,0.88),
                rgba(5,18,33,0.92)
            ),
            url("data:image/{mime};base64,{encoded}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        """

        break

st.markdown(
    f"""
    <style>

    .stApp {{
        background-color: #0B1728;
        {background_css}
        color: #E8F1FA;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stSidebar"] {{
        background: rgba(10,28,46,0.78);
        backdrop-filter: blur(12px);
        border-right: 1px solid #29465F;
    }}

    [data-testid="stSidebarContent"] {{
        background: transparent;
    }}

    .block-container {{
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1500px;
    }}

    h1, h2, h3 {{
        color: #E8F1FA !important;
    }}

    .main-title {{
        font-size: 42px;
        font-weight: 900;
        color: #A3E635;
        letter-spacing: 2px;
        margin-bottom: 4px;
    }}

    .subtitle {{
        font-size: 15px;
        color: #B5C8D9;
        margin-bottom: 25px;
    }}

    .section-title {{
        font-size: 23px;
        font-weight: 750;
        color: #A3E635;
        border-left: 4px solid #A3E635;
        padding-left: 12px;
        margin-top: 26px;
        margin-bottom: 16px;
    }}

    [data-testid="stMetric"] {{
        background: rgba(18,38,59,0.82);
        border: 1px solid #29465F;
        border-radius: 12px;
        padding: 18px;
    }}

    [data-testid="stMetricValue"] {{
        color: #A3E635;
    }}

    .stSelectbox div[data-baseweb="select"] > div {{
        background: rgba(18,38,59,0.92);
        border-color: #29465F;
        border-radius: 8px;
    }}

    .stButton > button {{
        background: #A3E635;
        color: #0B1728;
        border: none;
        border-radius: 8px;
        font-weight: 700;
    }}

    .stButton > button:hover {{
        background: #BEF264;
        color: #0B1728;
    }}

    .player-card {{
        background: rgba(18,38,59,0.75);
        border: 1px solid #29465F;
        border-radius: 14px;
        padding: 20px;
        text-align: center;
    }}

    .player-name {{
        font-size: 24px;
        font-weight: 750;
        color: #E8F1FA;
    }}

    .player-role {{
        font-size: 13px;
        font-weight: 700;
        color: #A3E635;
        letter-spacing: 1px;
        margin-bottom: 8px;
    }}

    .player-photo {{
        width: 150px;
        height: 175px;
        object-fit: cover;
        border-radius: 12px;
        border: 2px solid #38536B;
        margin: 12px auto;
    }}

    .player-placeholder {{
        font-size: 85px;
        padding: 20px;
    }}

    .table-wrapper {{
        overflow-x: auto;
        border: 1px solid #29465F;
        border-radius: 10px;
    }}

    .scout-table {{
        width: 100%;
        border-collapse: collapse;
        font-size: 14px;
        color: #E8F1FA;
    }}

    .scout-table th {{
        background: #1B3B52;
        padding: 12px;
        text-align: center;
        white-space: nowrap;
    }}

    .scout-table td {{
        padding: 10px;
        border-bottom: 1px solid #29465F;
        text-align: center;
        white-space: nowrap;
    }}

    .scout-table tr:nth-child(odd) {{
        background: rgba(18,38,59,0.88);
    }}

    .scout-table tr:nth-child(even) {{
        background: rgba(25,48,69,0.88);
    }}

    .scout-table tr:hover {{
        background: #29465F;
    }}

    .footer {{
        text-align: center;
        color: #8EA9BF;
        font-size: 13px;
        padding-top: 30px;
    }}

    </style>
    """,
    unsafe_allow_html=True
)

# ==================================================
# ATTRIBUTE CONFIGURATION
# ==================================================

OUTFIELD_ATTRIBUTES = [
    "pace",
    "shooting",
    "passing",
    "dribbling",
    "defending",
    "physic"
]

GK_ATTRIBUTES = [
    "gk_diving",
    "gk_handling",
    "gk_kicking",
    "gk_reflexes",
    "gk_speed",
    "gk_positioning"
]

ATTRIBUTE_LABELS = {
    "pace": "Pace",
    "shooting": "Shooting",
    "passing": "Passing",
    "dribbling": "Dribbling",
    "defending": "Defending",
    "physic": "Physical",
    "gk_diving": "Diving",
    "gk_handling": "Handling",
    "gk_kicking": "Kicking",
    "gk_reflexes": "Reflexes",
    "gk_speed": "Speed",
    "gk_positioning": "Positioning"
}

COLUMN_LABELS = {
    "short_name": "Player",
    "club": "Club",
    "age": "Age",
    "overall": "Overall",
    "potential": "Potential",
    "primary_position": "Position",
    "player_positions": "Positions",
    "nationality": "Nationality",
    "value_eur": "Market Value",
    "weak_attribute": "Weak Attribute",
    "attribute_value": "Player Attribute",
    "position_average": "Position Average",
    "attribute_deficit": "Deficit",
    **ATTRIBUTE_LABELS
}

# ==================================================
# HELPER FUNCTIONS
# ==================================================

def section(title):

    st.markdown(
        f'<div class="section-title">{html.escape(title)}</div>',
        unsafe_allow_html=True
    )


def money(value):

    if pd.isna(value):
        return "N/A"

    amount = float(value) / 1_000_000

    formatted = f"{amount:.2f}".rstrip("0").rstrip(".")

    return f"€{formatted}M"


def format_number(value):

    if pd.isna(value):
        return "—"

    if isinstance(value, float):
        return f"{value:.2f}".rstrip("0").rstrip(".")

    return value


def get_attributes(position):

    if position == "GK":
        return GK_ATTRIBUTES

    return OUTFIELD_ATTRIBUTES


def show_table(data):

    if data.empty:
        st.info("No records available.")
        return

    table = data.copy()

    if "value_eur" in table.columns:

        table["value_eur"] = table[
            "value_eur"
        ].apply(money)

    if "weak_attribute" in table.columns:

        table["weak_attribute"] = table[
            "weak_attribute"
        ].replace(ATTRIBUTE_LABELS)

    for column in table.columns:

        if pd.api.types.is_numeric_dtype(table[column]):

            table[column] = table[column].apply(
                format_number
            )

    table = table.rename(columns=COLUMN_LABELS)

    table_html = table.to_html(
        index=False,
        escape=True,
        border=0,
        classes="scout-table"
    )

    st.markdown(
        f'<div class="table-wrapper">{table_html}</div>',
        unsafe_allow_html=True
    )


# ==================================================
# PLAYER PHOTOGRAPHS
# ==================================================

PHOTO_CACHE = ASSETS_PATH / "player_photos"
PHOTO_CACHE.mkdir(parents=True, exist_ok=True)


@st.cache_data(ttl=86400, show_spinner=False)
def get_player_photo(player_id, full_name):

    cache_file = PHOTO_CACHE / f"{player_id}.txt"

    if cache_file.exists():

        cached = cache_file.read_text().strip()

        if cached.startswith("https://"):
            return cached

    try:

        response = requests.get(
            "https://en.wikipedia.org/w/api.php",
            params={
                "action": "query",
                "format": "json",
                "titles": full_name,
                "redirects": 1,
                "prop": "pageimages|description",
                "pithumbsize": 400
            },
            headers={
                "User-Agent":
                "FootballBDAAcademicProject/1.0"
            },
            timeout=6
        )

        response.raise_for_status()

        pages = response.json().get(
            "query", {}
        ).get("pages", {})

        for page in pages.values():

            description = page.get(
                "description", ""
            ).lower()

            # Avoid unrelated people with similar names
            if not any(
                word in description
                for word in [
                    "football",
                    "soccer",
                    "goalkeeper"
                ]
            ):
                continue

            photo = page.get(
                "thumbnail", {}
            ).get("source")

            if photo and photo.startswith("https://"):

                cache_file.write_text(photo)

                return photo

    except Exception:
        pass

    return None


def player_card(player, role):

    player_id = int(player["sofifa_id"])

    matches = df[df["sofifa_id"] == player_id]

    full_name = (
        str(matches.iloc[0]["long_name"])
        if not matches.empty
        else str(player["short_name"])
    )

    photo = get_player_photo(
        player_id,
        full_name
    )

    name = html.escape(str(player["short_name"]))
    club = html.escape(str(player["club"]))
    position = html.escape(str(player["primary_position"]))

    if photo:

        photo_html = (
            f'<img class="player-photo" '
            f'src="{html.escape(photo, quote=True)}" '
            f'alt="{name}" '
            f'onerror="this.style.display=\'none\'">'
        )

    else:

        photo_html = (
            '<div class="player-placeholder">👤</div>'
        )

    card_html = f"""
<div class="player-card">
<div class="player-role">{html.escape(role)}</div>
<div class="player-name">{name}</div>
{photo_html}
<div>{club} | {position}</div>
<div style="color:#A3E635;font-size:34px;font-weight:800;margin-top:10px;">
{int(player["overall"])}
</div>
<div>Overall Rating</div>
<div style="margin-top:10px;">
Age: {int(player["age"])} &nbsp; | &nbsp; {money(player["value_eur"])}
</div>
</div>
"""

    st.markdown(
        card_html.strip(),
        unsafe_allow_html=True
    )

# ==================================================
# CACHED SPARK OPERATIONS
# ==================================================

@st.cache_data(show_spinner=False)
def get_weak_players(club):

    return engine.identify_club_weak_players(
        club,
        limit=8
    )


@st.cache_data(show_spinner=False)
def get_replacements(player_id, budget):

    return engine.recommend_player_replacements(
        player_id=int(player_id),
        budget_million=budget,
        limit=5
    )


@st.cache_data(show_spinner=False)
def get_lineup(club, formation):

    return engine.recommend_starting_xi(
        club,
        formation
    )


# ==================================================
# COMPARISON CHARTS
# ==================================================

def style_chart(fig, height=420):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            color="#E8F1FA",
            size=13
        ),
        height=height,
        margin=dict(
            l=35,
            r=35,
            t=45,
            b=45
        ),
        legend=dict(
            orientation="h",
            y=-0.15
        )
    )

    return fig


def comparison_charts(original, replacement):

    attributes = get_attributes(
        original["primary_position"]
    )

    labels = [
        ATTRIBUTE_LABELS[a]
        for a in attributes
    ]

    original_values = [
        float(original[a])
        for a in attributes
    ]

    replacement_values = [
        float(replacement[a])
        for a in attributes
    ]

    original_name = original["short_name"]
    replacement_name = replacement["short_name"]

    # Bar chart
    bar = go.Figure()

    bar.add_trace(
        go.Bar(
            name=original_name,
            x=labels,
            y=original_values,
            marker_color="#60A5FA",
            text=original_values,
            textposition="outside"
        )
    )

    bar.add_trace(
        go.Bar(
            name=replacement_name,
            x=labels,
            y=replacement_values,
            marker_color="#A3E635",
            text=replacement_values,
            textposition="outside"
        )
    )

    bar.update_layout(
        barmode="group",
        title="Attribute Comparison"
    )

    bar.update_yaxes(
        range=[0, 110],
        gridcolor="#29465F"
    )

    style_chart(bar)

    # Radar chart
    radar = go.Figure()

    radar.add_trace(
        go.Scatterpolar(
            r=original_values + [original_values[0]],
            theta=labels + [labels[0]],
            name=original_name,
            fill="toself",
            fillcolor="rgba(96,165,250,0.20)",
            line=dict(color="#60A5FA", width=3)
        )
    )

    radar.add_trace(
        go.Scatterpolar(
            r=replacement_values + [
                replacement_values[0]
            ],
            theta=labels + [labels[0]],
            name=replacement_name,
            fill="toself",
            fillcolor="rgba(163,230,53,0.20)",
            line=dict(color="#A3E635", width=3)
        )
    )

    radar.update_layout(
        title="Player Attribute Profile",
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(
                visible=True,
                range=[0,100],
                gridcolor="#29465F"
            ),
            angularaxis=dict(
                gridcolor="#29465F"
            )
        )
    )

    style_chart(radar)

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            bar,
            width="stretch"
        )

    with col2:
        st.plotly_chart(
            radar,
            width="stretch"
        )


# ==================================================
# RECOMMENDATION DISPLAY
# ==================================================

def show_recommendations(player_id, budget):

    with st.spinner("Finding suitable substitutes..."):

        original, recommendations = get_replacements(
            player_id,
            budget
        )

    section("Selected Player")

    player_card(
        original,
        "ORIGINAL PLAYER"
    )

    section("Top 5 Replacement Recommendations")

    st.caption(
        "Position matching, budget filtering and "
        "position-specific attribute sorting using Apache Spark."
    )

    if recommendations.empty:

        st.warning(
            "No eligible substitutes within this budget. "
            "Try increasing the replacement budget."
        )

        return

    attributes = get_attributes(
        original["primary_position"]
    )

    columns = [
        "short_name",
        "club",
        "age",
        "player_positions",
        "overall"
    ] + attributes + ["value_eur"]

    show_table(
        recommendations[columns]
    )

    best = recommendations.iloc[0]

    section("Original Player vs Best Replacement")

    left, right = st.columns(2)

    with left:

        player_card(
            original,
            "ORIGINAL PLAYER"
        )

    with right:

        player_card(
            best,
            "BEST AVAILABLE SUBSTITUTE"
        )

    original_name = original["short_name"]
    best_name = best["short_name"]

    if original_name == best_name:
        best_name += " (Replacement)"

    rows = []

    for attribute in attributes:

        difference = (
            float(best[attribute]) -
            float(original[attribute])
        )

        rows.append({
            "Attribute": ATTRIBUTE_LABELS[attribute],
            original_name: original[attribute],
            best_name: best[attribute],
            "Difference": f"{difference:+.0f}"
        })

    for attribute in ["overall", "potential"]:

        difference = (
            float(best[attribute]) -
            float(original[attribute])
        )

        rows.append({
            "Attribute": attribute.title(),
            original_name: original[attribute],
            best_name: best[attribute],
            "Difference": f"{difference:+.0f}"
        })

    rows.append({
        "Attribute": "Market Value",
        original_name: money(original["value_eur"]),
        best_name: money(best["value_eur"]),
        "Difference": "—"
    })

    section("Detailed Attribute Comparison")

    show_table(pd.DataFrame(rows))

    section("Performance Visualization")

    comparison_charts(original, best)

    st.caption(
        "Negative differences are allowed. "
        "A substitute does not need to outperform "
        "the original player."
    )

    st.download_button(
        "Download Replacement Recommendations",
        recommendations.to_csv(index=False),
        file_name="player_recommendations.csv",
        mime="text/csv"
    )


# ==================================================
# SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown("## ⚽ Team Settings")

    mode = st.selectbox(
        "Select Analysis Mode",
        [
            "Club Analysis",
            "Player Analysis",
            "Starting XI"
        ]
    )

    st.divider()

    clubs = sorted(
        df["club"].dropna().unique()
    )

    if mode in ["Club Analysis", "Starting XI"]:

        selected_club = st.selectbox(
            "Select Football Club",
            clubs,
            index=(
                clubs.index("FC Barcelona")
                if "FC Barcelona" in clubs
                else 0
            )
        )

    if mode in ["Club Analysis", "Player Analysis"]:

        budget = st.slider(
            "Replacement Budget (€M)",
            min_value=1,
            max_value=200,
            value=50,
            step=1
        )

        st.markdown(
            f"### €{budget}M"
        )

    if mode == "Player Analysis":

        player_options = df.sort_values(
            ["short_name", "club"]
        )

        player_labels = {

            int(row["sofifa_id"]):

            f'{row["short_name"]} | '
            f'{row["club"]} | '
            f'{row["primary_position"]}'

            for _, row in player_options.iterrows()
        }

        selected_player_id = st.selectbox(
            "Search or Select Player",
            options=list(player_labels.keys()),
            format_func=lambda x: player_labels[x]
        )

    if mode == "Starting XI":

        formation = st.selectbox(
            "Select Formation",
            list(engine.formations.keys())
        )

    st.divider()

    st.caption("Apache Spark Analytics Engine")
    st.caption("FIFA 20 Player Dataset")
    st.caption("M.Tech Big Data Analytics Project")


# ==================================================
# MAIN HEADER
# ==================================================

st.markdown(
    """
    <div class="main-title">⚽ FOOTBALL SCOUT</div>

    <div class="subtitle">
        Intelligent Football Player Selection
        and Team Recommendation Using Big Data Analytics
    </div>
    """,
    unsafe_allow_html=True
)


# ==================================================
# MODE 1: CLUB ANALYSIS
# ==================================================

if mode == "Club Analysis":

    st.header(selected_club)

    squad = df[
        df["club"] == selected_club
    ].copy()

    with st.spinner("Analyzing club squad..."):

        weak_players = get_weak_players(
            selected_club
        )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Squad Players",
        len(squad)
    )

    c2.metric(
        "Average Overall",
        round(squad["overall"].mean(), 2)
    )

    c3.metric(
        "Squad Market Value",
        money(squad["value_eur"].sum())
    )

    c4.metric(
        "Potential Weak Players",
        len(weak_players)
    )

    section("Club Squad")

    with st.expander(
        "View Complete Squad",
        expanded=False
    ):

        show_table(
            squad[
                [
                    "short_name",
                    "primary_position",
                    "age",
                    "overall",
                    "potential",
                    "value_eur"
                ]
            ].sort_values(
                "overall",
                ascending=False
            )
        )

    section("Weak Player Identification")

    st.caption(
        "Players with below-average key positional "
        "attributes, compared with dataset benchmarks."
    )

    if weak_players.empty:

        st.success(
            "No players meet the current weakness criteria."
        )

    else:

        show_table(
            weak_players[
                [
                    "short_name",
                    "primary_position",
                    "overall",
                    "weak_attribute",
                    "attribute_value",
                    "position_average",
                    "attribute_deficit",
                    "value_eur"
                ]
            ]
        )

        weak_labels = {

            int(row["sofifa_id"]):

            f'{row["short_name"]} '
            f'({row["primary_position"]})'

            for _, row in weak_players.iterrows()
        }

        selected_player_id = st.selectbox(
            "Select Player to Replace",
            options=list(weak_labels.keys()),
            format_func=lambda x: weak_labels[x]
        )

        show_recommendations(
            selected_player_id,
            budget
        )


# ==================================================
# MODE 2: PLAYER ANALYSIS
# ==================================================

elif mode == "Player Analysis":

    st.header("Player Replacement Analysis")

    show_recommendations(
        selected_player_id,
        budget
    )


# ==================================================
# MODE 3: STARTING XI
# ==================================================

elif mode == "Starting XI":

    st.header(
        f"{selected_club} — Starting XI"
    )

    with st.spinner("Selecting starting lineup..."):

        lineup = get_lineup(
            selected_club,
            formation
        )

    selected = lineup[
        lineup["Status"] == "Selected"
    ]

    c1, c2, c3 = st.columns(3)

    c1.metric("Formation", formation)

    c2.metric(
        "Selected Players",
        f"{len(selected)}/11"
    )

    c3.metric(
        "Average Overall",
        round(selected["Overall"].mean(), 2)
        if not selected.empty
        else "N/A"
    )

    section("Recommended Starting XI")

    pitch = engine.draw_football_pitch(
        lineup,
        formation,
        selected_club
    )

    st.plotly_chart(
        pitch,
        width="stretch"
    )

    section("Starting Lineup Details")

    show_table(lineup)

    if len(selected) < 11:

        st.warning(
            "Some formation positions could not "
            "be filled by eligible squad players."
        )

    section("Starting XI Player Profiles")

    if not selected.empty:

        columns = st.columns(4)

        for i, (_, row) in enumerate(
            selected.iterrows()
        ):

            player_id = int(row["Player ID"])

            player_data = df[
                df["sofifa_id"] == player_id
            ]

            if not player_data.empty:

                with columns[i % 4]:

                    player_card(
                        player_data.iloc[0],
                        str(row["Position"])
                    )

    st.download_button(
        "Download Starting XI",
        lineup.to_csv(index=False),
        file_name="starting_xi.csv",
        mime="text/csv"
    )

# ==================================================
# FOOTER
# ==================================================

st.markdown(
    """
    <div class="footer">
        Hadoop · MapReduce · Apache Pig ·
        Apache Hive · Apache Spark · Streamlit
        <br>
        Academic Football Analytics Project | FIFA 20
    </div>
    """,
    unsafe_allow_html=True
)
