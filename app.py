
import inspect
from urllib.parse import quote_plus

import pandas as pd
import plotly.express as px
import streamlit as st


# =========================================================
# OPTIONAL BACKEND
# =========================================================

calculate_roof_capacity = None

try:
    from backend.map import calculate_roof_capacity
except ImportError:
    pass


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="SolarAI | Solar Planning",
    page_icon="☀️",
    layout="wide",
    initial_sidebar_state="expanded",
)

ss = st.session_state

BTN_FULL = (
    {"width": "stretch"}
    if "width" in inspect.signature(st.button).parameters
    else {"use_container_width": True}
)

IMG_FULL = (
    {"width": "stretch"}
    if "width" in inspect.signature(st.image).parameters
    else {"use_container_width": True}
)


# =========================================================
# DESIGN SYSTEM - ORIGINAL UI
# =========================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root {
    --forest: #123B32;
    --forest-light: #245344;
    --emerald: #15966A;
    --emerald-dark: #117C57;
    --amber: #F2B544;
    --amber-dark: #E0A02B;
    --bg: #F5F8F6;
    --surface: #FFFFFF;
    --soft: #EAF3EE;
    --line: #DFE9E3;
    --ink: #263B35;
    --muted: #5B6C64;
}

.stApp {
    background-color: var(--bg);
    color: var(--ink);
}

.stApp, .stApp h1, .stApp h2, .stApp h3, .stApp h4,
.stApp p, .stApp li, .stApp label, .stApp button,
.stApp input, .stApp textarea {
    font-family: "Plus Jakarta Sans", "Segoe UI", sans-serif;
}

.block-container {
    max-width: 1280px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

#MainMenu, footer, .stDeployButton {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background-color: transparent;
}

h1 {
    color: var(--forest) !important;
    font-size: 2.2rem !important;
    font-weight: 800 !important;
    letter-spacing: -0.6px;
    line-height: 1.2 !important;
}

h2 {
    color: var(--forest) !important;
    font-size: 1.5rem !important;
    font-weight: 700 !important;
}

h3 {
    color: var(--forest) !important;
    font-size: 1.1rem !important;
    font-weight: 700 !important;
}

.stApp .stMarkdown p,
.stApp label {
    color: var(--muted);
}

.stApp [data-testid="stCaptionContainer"] {
    color: var(--muted);
}

.page-description {
    color: var(--muted);
    font-size: 1.02rem;
    line-height: 1.7;
    max-width: 46rem;
    margin-top: -6px;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--surface);
    border: 1px solid var(--line);
    border-radius: 12px;
}

/* Workflow */

.stepper {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin: 18px 0 22px 0;
}

.step {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 8px 16px 8px 8px;
    border: 1px solid var(--line);
    border-radius: 999px;
    background: var(--surface);
    color: var(--muted);
    font-size: 0.88rem;
    font-weight: 600;
}

.step-marker {
    width: 26px;
    height: 26px;
    border-radius: 50%;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 0.78rem;
    font-weight: 700;
    background: var(--soft);
    color: var(--forest);
}

.step-done .step-marker {
    background: var(--emerald);
    color: #FFFFFF;
}

.step-active {
    border-color: var(--forest);
    color: var(--forest);
    box-shadow: 0 0 0 3px rgba(21, 150, 106, 0.14);
}

.step-active .step-marker {
    background: var(--forest);
    color: #FFFFFF;
}

/* Badges and placeholders */

.badge {
    display: inline-block;
    padding: 3px 11px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    background: var(--soft);
    color: var(--forest);
}

.badge-pending {
    background: #FDF1D6;
    color: #7A5410;
}

.placeholder {
    border: 1px dashed #AFC8B9;
    border-radius: 10px;
    background: #F8FAF8;
    padding: 2.6rem 1rem;
    text-align: center;
}

.placeholder-title {
    color: var(--forest);
    font-weight: 700;
    margin-bottom: 4px;
}

.placeholder-text {
    color: var(--muted);
    font-size: 0.92rem;
}

.step-number {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: var(--forest);
    color: #FFFFFF;
    font-size: 0.85rem;
    font-weight: 700;
    margin-bottom: 10px;
}

.tip-list {
    margin: 0;
    padding-left: 1.1rem;
    color: var(--muted);
    line-height: 1.9;
    font-size: 0.94rem;
}

/* Home hero */

.st-key-hero {
    background-color: var(--forest);
    border-radius: 16px;
    padding: 2.2rem 2.4rem;
}

.st-key-hero .hero-title {
    color: #FFFFFF;
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -0.8px;
    margin-bottom: 0.9rem;
}

.st-key-hero .hero-text {
    color: #C9DDD3;
    font-size: 1.05rem;
    line-height: 1.7;
    max-width: 34rem;
    margin-bottom: 1.4rem;
}

.st-key-hero .ready-title {
    color: #FFFFFF;
    font-weight: 700;
    margin-bottom: 0.4rem;
}

.st-key-hero ul {
    color: #C9DDD3;
    padding-left: 1.1rem;
    line-height: 1.9;
    margin: 0;
}

.st-key-hero .stButton > button {
    background-color: var(--amber);
    border-color: var(--amber);
}

.st-key-hero .stButton > button:hover {
    background-color: var(--amber-dark);
    border-color: var(--amber-dark);
}

.st-key-hero .stButton > button p {
    color: var(--forest) !important;
    font-weight: 700;
}

/* Sidebar */

section[data-testid="stSidebar"] {
    background-color: var(--forest);
    border-right: 1px solid #214D41;
}

section[data-testid="stSidebar"] * {
    color: #F5F8F6 !important;
}

section[data-testid="stSidebar"] .brand {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 6px;
}

section[data-testid="stSidebar"] .brand-mark {
    width: 38px;
    height: 38px;
    border-radius: 10px;
    background: var(--amber);
    color: var(--forest) !important;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.3rem;
}

section[data-testid="stSidebar"] .brand-name {
    font-size: 1.25rem;
    font-weight: 800;
    line-height: 1.1;
}

section[data-testid="stSidebar"] .brand-tag {
    font-size: 0.78rem;
    opacity: 0.7;
}

section[data-testid="stSidebar"] .side-heading {
    font-size: 0.8rem;
    font-weight: 700;
    opacity: 0.65;
    margin: 4px 0 8px 0;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] {
    width: 100%;
    padding: 10px 14px;
    margin: 0 0 2px 0;
    border-radius: 8px;
    font-size: 0.95rem;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    display: none;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:hover {
    background-color: var(--forest-light);
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) {
    background-color: var(--forest-light);
    font-weight: 700;
}

section[data-testid="stSidebar"] .side-status {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 6px 2px;
    font-size: 0.88rem;
}

section[data-testid="stSidebar"] .side-status-value {
    margin-left: auto;
    font-size: 0.8rem;
    opacity: 0.65;
}

section[data-testid="stSidebar"] .dot {
    width: 9px;
    height: 9px;
    border-radius: 50%;
    background: #4B7466;
}

section[data-testid="stSidebar"] .dot-on {
    background: #4FD6A2;
}

section[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    border: 1px solid #3D6A5B;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: var(--forest-light);
}

/* Metrics */

[data-testid="stMetric"] {
    background-color: #F1F7F3;
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 16px 18px;
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 0.85rem;
}

[data-testid="stMetricValue"] {
    color: var(--forest) !important;
    font-weight: 800;
    font-size: 1.6rem;
}

/* Buttons */

.stButton > button {
    border-radius: 8px;
    min-height: 44px;
    font-weight: 600;
    border: 1px solid #D5E2DA;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}

.stButton > button[kind="primary"] {
    background-color: var(--emerald);
    border-color: var(--emerald);
    color: #FFFFFF;
}

.stButton > button[kind="primary"]:hover {
    background-color: var(--emerald-dark);
    border-color: var(--emerald-dark);
}

.stButton > button:focus-visible {
    outline: 3px solid rgba(21, 150, 106, 0.35);
    outline-offset: 2px;
}

/* Inputs */

div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border-radius: 8px;
}

div[data-baseweb="input"],
div[data-baseweb="select"] > div {
    border: 1px solid #D5E2DA;
    min-height: 44px;
}

[data-testid="stFileUploader"] section {
    background-color: #F8FAF8;
    border: 1px dashed #AFC8B9;
    border-radius: 10px;
}

[data-testid="stAlert"] {
    border-radius: 10px;
}

hr {
    border-color: var(--line);
}

.stProgress > div > div > div {
    background-color: var(--emerald);
}

</style>
""",
    unsafe_allow_html=True,
)


# =========================================================
# SESSION STATE
# =========================================================

ss.setdefault("page", "Home")
ss.setdefault("site_info", {})
ss.setdefault("customer_name", ss["site_info"].get("customer_name", ""))
ss.setdefault("roof_details", {})
ss.setdefault("cost_requirements", {})


# =========================================================
# CONSTANTS
# =========================================================

PAGES = [
    "Home",
    "Site Assessment",
    "Roof Analysis",
    "Solar Prediction",
    "Cost Estimation",
]

WORKFLOW = [
    ("Site assessment", "Select your property location and provide electricity details."),
    ("Roof analysis", "Review roof characteristics and available installation space."),
    ("Solar prediction", "View expected solar generation, savings and system performance."),
    ("Cost estimation", "Prepare an equipment and installation budget."),
]

PROPERTY_TO_INSTALLATION = {
    "House": "Residential",
    "Commercial": "Commercial",
    "Industrial": "Industrial",
}


# Illustrative rates only. Replace with verified supplier pricing.
PANEL_RATES = {
    "Monocrystalline": 28000,
    "Polycrystalline": 24000,
    "TOPCon": 32000,
}

INVERTER_RATES = {
    "On-Grid": 25000,
    "Off-Grid": 30000,
    "Hybrid": 38000,
}

INSTALLATION_RATE_PER_KW = 12000


# =========================================================
# HELPERS
# =========================================================

def navigate(target):
    ss["page"] = target


def reset_data():
    ss["site_info"] = {}
    ss["customer_name"] = ""
    ss["roof_details"] = {}
    ss["cost_requirements"] = {}


def workflow_progress():
    return {
        1: bool(ss["site_info"]),
        2: bool(ss["roof_details"]),
        3: bool(ss.get("prediction_viewed", False)),
        4: bool(ss["cost_requirements"]),
    }


def stepper(current):
    done = workflow_progress()
    items = []

    for number, (label, _) in enumerate(WORKFLOW, start=1):
        classes = ["step"]

        if number == current:
            classes.append("step-active")

        if done[number]:
            classes.append("step-done")

        marker = "✓" if done[number] else str(number)

        items.append(
            f'<div class="{" ".join(classes)}">'
            f'<span class="step-marker">{marker}</span>{label}</div>'
        )

    st.markdown(
        f'<div class="stepper">{"".join(items)}</div>',
        unsafe_allow_html=True,
    )


def page_header(title, description, step):
    st.title(title)

    st.markdown(
        f'<p class="page-description">{description}</p>',
        unsafe_allow_html=True,
    )

    stepper(step)


def section_heading(title, description=None):
    st.subheader(title)

    if description:
        st.caption(description)


def badge(text, kind=""):
    css = "badge badge-pending" if kind == "pending" else "badge"
    return f'<span class="{css}">{text}</span>'


def placeholder(title, text):
    st.markdown(
        f'<div class="placeholder">'
        f'<div class="placeholder-title">{title}</div>'
        f'<div class="placeholder-text">{text}</div>'
        f"</div>",
        unsafe_allow_html=True,
    )


def show_google_map(address, city):
    """Display a Google Maps search result for the entered property address."""

    search_location = f"{address}, {city}".strip(", ")
    encoded_location = quote_plus(search_location)

    map_url = (
        "https://maps.google.com/maps"
        f"?q={encoded_location}&t=&z=15&ie=UTF8&iwloc=&output=embed"
    )

    st.components.v1.iframe(
        src=map_url,
        height=450,
        scrolling=False,
    )


def property_overview(site_info):
    with st.container(border=True):
        if site_info:
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Customer",
                site_info.get("customer_name", "Not provided"),
            )

            col2.metric(
                "Location",
                site_info.get("city", "Not provided"),
            )

            col3.metric(
                "Monthly usage",
                f'{site_info.get("monthly_units", 0):,} units',
            )

            col4.metric(
                "Monthly bill",
                f'Rs. {site_info.get("monthly_bill", 0):,}',
            )

        else:
            st.info(
                "No property details yet. Complete the Site Assessment "
                "to see them here."
            )

            st.button(
                "Go to Site Assessment",
                on_click=navigate,
                args=("Site Assessment",),
                key="overview_go_site",
            )


def nav_row(back=None, forward=None, forward_disabled=False):
    st.write("")
    st.divider()

    col_back, _, col_next = st.columns([1, 1.4, 1])

    with col_back:
        if back:
            st.button(
                f"Back to {back}",
                on_click=navigate,
                args=(back,),
                key=f"back_{back}",
                **BTN_FULL,
            )

    with col_next:
        if forward:
            st.button(
                f"Continue to {forward}",
                on_click=navigate,
                args=(forward,),
                key=f"next_{forward}",
                disabled=forward_disabled,
                **BTN_FULL,
            )


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.markdown(
    '<div class="brand">'
    '<div class="brand-mark">☀</div>'
    "<div>"
    '<div class="brand-name">SolarAI</div>'
    '<div class="brand-tag">Solar planning workspace</div>'
    "</div></div>",
    unsafe_allow_html=True,
)

st.sidebar.write("")

page = st.sidebar.radio(
    "Navigation",
    PAGES,
    key="page",
    label_visibility="collapsed",
)

st.sidebar.write("")

st.sidebar.markdown(
    '<div class="side-heading">Your progress</div>',
    unsafe_allow_html=True,
)

_done = workflow_progress()

_status_rows = [
    ("Site assessment", _done[1], "Saved" if _done[1] else "Not started"),
    ("Roof analysis", _done[2], "Saved" if _done[2] else "Not started"),
    ("Solar prediction", False, "Demo / model pending"),
    (
        "Cost estimate",
        _done[4],
        "Saved" if _done[4] else "Not started",
    ),
]

st.sidebar.markdown(
    "".join(
        f'<div class="side-status">'
        f'<span class="dot {"dot-on" if on else ""}"></span>{label}'
        f'<span class="side-status-value">{value}</span></div>'
        for label, on, value in _status_rows
    ),
    unsafe_allow_html=True,
)

st.sidebar.write("")

st.sidebar.button(
    "Clear saved data",
    on_click=reset_data,
    key="reset_data",
    **BTN_FULL,
)


# =========================================================
# HOME PAGE
# =========================================================

if page == "Home":

    with st.container(key="hero"):

        col1, col2 = st.columns([1.5, 1], gap="large")

        with col1:

            st.markdown(
                '<div class="hero-title">'
                "Plan your solar installation with confidence."
                "</div>"
                '<div class="hero-text">'
                "Assess your property, review your roof, predict solar "
                "generation and estimate installation costs — all in one place."
                "</div>",
                unsafe_allow_html=True,
            )

            st.markdown(
                '<div class="ready-title">Before you begin</div>',
                unsafe_allow_html=True,
            )

            customer_name = st.text_input(
                "Customer Name",
                key="customer_name",
                placeholder="Enter your full name",
            )

            if st.button(
                "Start site assessment",
                type="primary",
                key="hero_start",
            ):

                if not customer_name.strip():
                    st.error("Please enter your name before starting.")

                else:
                    ss["customer_name"] = customer_name.strip()
                    ss["page"] = "Site Assessment"
                    st.rerun()

        with col2:

            st.markdown(
                '<div class="ready-title">Have these ready</div>'
                "<ul>"
                "<li>Your property address</li>"
                "<li>A recent electricity bill</li>"
                "<li>Your roof details</li>"
                "<li>Your preferred solar system size (optional)</li>"
                "</ul>",
                unsafe_allow_html=True,
            )

    st.write("")

    section_heading(
        "How it works",
        "Four connected stages of solar planning.",
    )

    columns = st.columns(4)

    for number, (column, (label, description)) in enumerate(
        zip(columns, WORKFLOW),
        start=1,
    ):
        with column:
            with st.container(border=True):
                st.markdown(
                    f'<div class="step-number">{number}</div>',
                    unsafe_allow_html=True,
                )

                st.subheader(label)
                st.write(description)

    st.write("")

    section_heading("Why use SolarAI")

    col1, col2, col3 = st.columns(3, gap="large")

    with col1:
        st.markdown("**Location-based planning**")
        st.write(
            "Use your property location and electricity consumption "
            "as the starting point for solar assessment."
        )

    with col2:
        st.markdown("**Roof assessment**")
        st.write(
            "Record roof characteristics and prepare for available-area "
            "and shading analysis."
        )

    with col3:
        st.markdown("**Production and cost insights**")
        st.write(
            "Review illustrative solar production and prepare "
            "an equipment-based installation estimate."
        )


# =========================================================
# SITE ASSESSMENT
# =========================================================

elif page == "Site Assessment":

    page_header(
        "Site Assessment",
        "Select your property location and provide your electricity consumption details.",
        step=1,
    )

    saved_info = ss["site_info"]

    section_heading(
        "Customer details",
        "Your name was collected on the Home page.",
    )

    with st.container(border=True):
        st.markdown(f"**Customer:** {ss['customer_name']}")

    st.write("")

    section_heading(
        "Property details",
        "Enter the location where the solar system will be installed.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            city = st.text_input(
                "City",
                value=saved_info.get("city", ""),
                placeholder="For example, Islamabad",
                key="site_city",
            )

            property_options = [
                "House",
                "Commercial",
                "Industrial",
            ]

            saved_property = saved_info.get("property_type", "House")

            property_type = st.selectbox(
                "Property type",
                property_options,
                index=property_options.index(saved_property)
                if saved_property in property_options else 0,
                key="site_property_type",
            )

        with col2:

            address = st.text_input(
                "Property address",
                value=saved_info.get("address", ""),
                placeholder="Street, area or sector",
                key="site_address",
            )

            st.caption(
                "Enter the complete property address for a more accurate map result."
            )

    st.write("")

    section_heading(
        "Select your installation location",
        "View your property location on Google Maps.",
    )

    with st.container(border=True):

        if address.strip() and city.strip():

            show_google_map(address, city)

            st.caption(
                f"Showing Google Maps results for: {address}, {city}"
            )

        else:

            placeholder(
                "Your property map will appear here",
                "Enter your city and property address above to display the location.",
            )

    st.write("")

    section_heading(
        "Electricity consumption",
        "Provide your average monthly electricity usage.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            monthly_bill = st.number_input(
                "Monthly electricity bill (Rs.)",
                min_value=0,
                value=int(saved_info.get("monthly_bill", 0)),
                step=500,
                key="site_monthly_bill",
            )

        with col2:

            monthly_units = st.number_input(
                "Monthly consumption (units)",
                min_value=0,
                value=int(saved_info.get("monthly_units", 0)),
                step=50,
                key="site_monthly_units",
            )

        if monthly_bill > 0 and monthly_units > 0:

            st.info(
                f"Your average electricity rate is "
                f"Rs. {monthly_bill / monthly_units:,.2f} per unit."
            )

    st.write("")

    section_heading(
        "Electricity bill upload",
        "Optional: upload a recent electricity bill for reference.",
    )

    with st.container(border=True):

        bill_file = st.file_uploader(
            "Upload electricity bill",
            type=["pdf", "jpg", "jpeg", "png"],
            label_visibility="collapsed",
            key="bill_uploader",
        )

        if bill_file:
            st.success(f"Selected: {bill_file.name}")

        elif saved_info.get("bill_filename"):
            st.caption(
                f'Previously selected: {saved_info["bill_filename"]}'
            )

    st.write("")

    if st.button(
        "Save site assessment",
        type="primary",
        key="save_site",
        **BTN_FULL,
    ):

        problems = []

        if not ss["customer_name"].strip():
            problems.append("customer name")

        if not city.strip():
            problems.append("city")

        if not address.strip():
            problems.append("property address")

        if monthly_bill <= 0:
            problems.append("monthly bill")

        if monthly_units <= 0:
            problems.append("monthly consumption")

        if problems:

            st.error(
                "Please complete: " + ", ".join(problems) + "."
            )

        else:

            ss["site_info"] = {
                "customer_name": ss["customer_name"].strip(),
                "city": city.strip(),
                "property_type": property_type,
                "address": address.strip(),
                "monthly_bill": monthly_bill,
                "monthly_units": monthly_units,
                "bill_filename": (
                    bill_file.name
                    if bill_file
                    else saved_info.get("bill_filename", "")
                ),
            }

            st.success("Site assessment saved successfully.")

    nav_row(
        back="Home",
        forward="Roof Analysis",
        forward_disabled=not ss["site_info"],
    )


# =========================================================
# ROOF ANALYSIS
# =========================================================

elif page == "Roof Analysis":

    page_header(
        "Roof Analysis",
        "Record your roof characteristics and prepare for solar capacity assessment.",
        step=2,
    )

    section_heading(
        "Property overview",
        "Information from your site assessment.",
    )

    property_overview(ss["site_info"])

    st.write("")

    saved_roof = ss["roof_details"]

    section_heading(
        "Roof information",
        "Provide basic details about the roof.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            roof_type_options = [
                "Flat",
                "Sloped",
                "Metal",
                "Concrete",
                "Other",
            ]

            saved_roof_type = saved_roof.get("roof_type", "Flat")

            roof_type = st.selectbox(
                "Roof type",
                roof_type_options,
                index=roof_type_options.index(saved_roof_type)
                if saved_roof_type in roof_type_options else 0,
                key="roof_type",
            )

            shading_options = [
                "Low shading",
                "Moderate shading",
                "High shading",
            ]

            saved_shading = saved_roof.get("shading", "Moderate shading")

            shading = st.selectbox(
                "Estimated shading",
                shading_options,
                index=shading_options.index(saved_shading)
                if saved_shading in shading_options else 1,
                key="roof_shading",
            )

        with col2:

            obstacle_options = [
                "No major obstacles",
                "Water tanks",
                "Vents or chimneys",
                "Nearby trees",
                "Multiple obstacles",
            ]

            saved_obstacles = saved_roof.get(
                "obstacles",
                "No major obstacles",
            )

            obstacles = st.selectbox(
                "Roof obstacles",
                obstacle_options,
                index=obstacle_options.index(saved_obstacles)
                if saved_obstacles in obstacle_options else 0,
                key="roof_obstacles",
            )

            panel_options = [
                "Monocrystalline",
                "Polycrystalline",
                "TOPCon",
            ]

            saved_panel = saved_roof.get(
                "panel_type",
                "Monocrystalline",
            )

            panel_type = st.selectbox(
                "Preferred solar panel",
                panel_options,
                index=panel_options.index(saved_panel)
                if saved_panel in panel_options else 0,
                key="roof_panel",
            )

    st.write("")

    section_heading(
        "Map and roof boundary",
        "Google Maps displays the property location. Roof boundary drawing and coordinate extraction require a separate map integration.",
    )

    with st.container(border=True):

        site_info = ss["site_info"]

        if site_info.get("address") and site_info.get("city"):

            show_google_map(
                site_info["address"],
                site_info["city"],
            )

        else:

            placeholder(
                "Property location unavailable",
                "Complete Site Assessment first.",
            )

        st.markdown(
            badge("Roof boundary integration pending", "pending"),
            unsafe_allow_html=True,
        )

        st.caption(
            "The current Google Maps display does not capture polygon coordinates. "
            "The roof-capacity backend function needs those coordinates."
        )

    st.write("")

    section_heading(
        "Planned roof assessment",
        "These checks can be connected to the backend module.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        planned_checks = [
            "Available roof area",
            "Usable installation area",
            "Maximum panel quantity",
            "Maximum solar capacity",
        ]

        for index, check in enumerate(planned_checks):

            with (col1 if index % 2 == 0 else col2):

                st.markdown(
                    f"{check} &nbsp; {badge('Backend pending', 'pending')}",
                    unsafe_allow_html=True,
                )

        if calculate_roof_capacity is None:

            st.caption(
                "Roof capacity calculation module is not currently connected."
            )

        else:

            st.caption(
                "Roof capacity calculation function detected. "
                "Polygon coordinates are still required to run it."
            )

    st.write("")

    if st.button(
        "Save roof details",
        type="primary",
        key="save_roof",
        **BTN_FULL,
    ):

        ss["roof_details"] = {
            "roof_type": roof_type,
            "shading": shading,
            "obstacles": obstacles,
            "panel_type": panel_type,
        }

        st.success("Roof details saved successfully.")

    nav_row(
        back="Site Assessment",
        forward="Solar Prediction",
        forward_disabled=not ss["roof_details"],
    )


# =========================================================
# SOLAR PREDICTION
# =========================================================

elif page == "Solar Prediction":

    page_header(
        "Solar Prediction",
        "Explore expected solar production and potential electricity savings.",
        step=3,
    )

    site_info = ss["site_info"]

    section_heading(
        "Property overview",
        "Property information used by the prediction system.",
    )

    property_overview(site_info)

    st.write("")

    section_heading(
        "Solar performance summary",
        "Actual figures will be supplied by the connected AI prediction model.",
    )

    with st.container(border=True):

        st.markdown(
            badge("AI prediction model not connected", "pending"),
            unsafe_allow_html=True,
        )

        st.write("")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Recommended capacity", "Awaiting model")
        col2.metric("Monthly generation", "Awaiting model")
        col3.metric("Monthly savings", "Awaiting model")
        col4.metric("Payback period", "Awaiting model")

    st.write("")

    section_heading(
        "Monthly solar production",
        "Illustrative production profile. Actual predictions will come from the AI model.",
    )

    months = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec",
    ]

    generation = [
        520, 590, 680, 720,
        760, 740, 710, 690,
        650, 610, 540, 500,
    ]

    production_df = pd.DataFrame({
        "Month": months,
        "Generation (kWh)": generation,
    })

    with st.container(border=True):

        st.markdown(
            badge("Demonstration data only", "pending"),
            unsafe_allow_html=True,
        )

        st.write("")

        monthly_chart = px.bar(
            production_df,
            x="Month",
            y="Generation (kWh)",
            title="Illustrative monthly solar generation",
            labels={
                "Month": "Month",
                "Generation (kWh)": "Energy generation (kWh)",
            },
        )

        monthly_chart.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#263B35",
            title_font_color="#123B32",
            height=400,
            margin=dict(l=20, r=20, t=60, b=20),
        )

        monthly_chart.update_traces(marker_line_width=0)

        st.plotly_chart(
            monthly_chart,
            width="stretch",
        )

    st.write("")

    section_heading(
        "Daily generation profile",
        "Illustrative energy generation throughout a typical day.",
    )

    daily_data = pd.DataFrame({
        "Hour": list(range(6, 19)),
        "Generation (kW)": [
            0.2, 0.7, 1.5, 2.4, 3.2,
            3.8, 4.0, 3.7, 3.0, 2.2,
            1.3, 0.6, 0.1,
        ],
    })

    with st.container(border=True):

        daily_chart = px.area(
            daily_data,
            x="Hour",
            y="Generation (kW)",
            title="Illustrative daily solar generation",
            labels={
                "Hour": "Hour of day",
                "Generation (kW)": "Generation (kW)",
            },
        )

        daily_chart.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#263B35",
            title_font_color="#123B32",
            height=350,
            margin=dict(l=20, r=20, t=60, b=20),
        )

        st.plotly_chart(
            daily_chart,
            width="stretch",
        )

    st.write("")

    section_heading("How savings are evaluated")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("Electricity bill savings")

            st.write(
                "The estimated reduction in electricity costs "
                "when solar generation supplies part of your consumption."
            )

    with col2:

        with st.container(border=True):

            st.subheader("Investment recovery")

            st.write(
                "The estimated time required for electricity savings "
                "to recover the initial installation investment."
            )

    nav_row(
        back="Roof Analysis",
        forward="Cost Estimation",
    )


# =========================================================
# COST ESTIMATION
# =========================================================

elif page == "Cost Estimation":

    page_header(
        "Cost Estimation",
        "Configure your solar system and prepare an installation budget.",
        step=4,
    )

    site_info = ss["site_info"]
    saved_cost = ss["cost_requirements"]

    section_heading(
        "Property overview",
        "Details used for the installation estimate.",
    )

    property_overview(site_info)

    st.write("")

    section_heading(
        "System configuration",
        "Select the main requirements for your solar installation.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            capacity = st.number_input(
                "System capacity (kW)",
                min_value=0.0,
                max_value=1000.0,
                value=float(saved_cost.get("capacity", 0.0)),
                step=0.5,
                key="cost_capacity",
                help="Total rated output of the solar panels.",
            )

            panel_options = [
                "Monocrystalline",
                "Polycrystalline",
                "TOPCon",
            ]

            saved_panel = saved_cost.get(
                "panel_type",
                "Monocrystalline",
            )

            panel_type = st.selectbox(
                "Solar panel type",
                panel_options,
                index=panel_options.index(saved_panel)
                if saved_panel in panel_options else 0,
                key="cost_panel",
            )

        with col2:

            inverter_options = [
                "On-Grid",
                "Off-Grid",
                "Hybrid",
            ]

            saved_inverter = saved_cost.get(
                "inverter_type",
                "On-Grid",
            )

            inverter_type = st.selectbox(
                "Inverter type",
                inverter_options,
                index=inverter_options.index(saved_inverter)
                if saved_inverter in inverter_options else 0,
                key="cost_inverter",
            )

            installation_options = [
                "Residential",
                "Commercial",
                "Industrial",
            ]

            default_installation = PROPERTY_TO_INSTALLATION.get(
                site_info.get("property_type"),
                "Residential",
            )

            saved_installation = saved_cost.get(
                "installation_type",
                default_installation,
            )

            installation_type = st.selectbox(
                "Installation type",
                installation_options,
                index=installation_options.index(saved_installation)
                if saved_installation in installation_options else 0,
                key="cost_installation",
            )

    st.write("")

    section_heading(
        "Estimated installation cost",
        "Sample rates are used for frontend demonstration only.",
    )

    panel_rate = PANEL_RATES[panel_type]
    inverter_rate = INVERTER_RATES[inverter_type]

    estimated_panels = max(1, round(capacity * 1000 / 550)) if capacity > 0 else 0

    equipment_cost = (
        estimated_panels * panel_rate
        + capacity * inverter_rate * 1000
    )

    installation_cost = capacity * INSTALLATION_RATE_PER_KW * 1000

    total_cost = equipment_cost + installation_cost

    with st.container(border=True):

        st.markdown(
            badge("Illustrative sample pricing", "pending"),
            unsafe_allow_html=True,
        )

        st.write("")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Equipment cost",
            f"Rs. {equipment_cost:,.0f}" if capacity > 0 else "—",
        )

        col2.metric(
            "Installation cost",
            f"Rs. {installation_cost:,.0f}" if capacity > 0 else "—",
        )

        col3.metric(
            "Total estimate",
            f"Rs. {total_cost:,.0f}" if capacity > 0 else "—",
        )

        st.caption(
            "These sample rates are not verified supplier prices or a final quotation. "
            "The Excel/RAG pricing integration is still pending."
        )

    st.write("")

    if st.button(
        "Save system requirements",
        type="primary",
        key="save_cost",
        **BTN_FULL,
    ):

        if capacity <= 0:

            st.error("Enter a system capacity greater than 0 kW.")

        else:

            ss["cost_requirements"] = {
                "capacity": capacity,
                "panel_type": panel_type,
                "inverter_type": inverter_type,
                "installation_type": installation_type,
                "equipment_cost": equipment_cost,
                "installation_cost": installation_cost,
                "total_cost": total_cost,
            }

            st.success("System requirements saved successfully.")

    st.write("")

    section_heading(
        "Quotation summary",
        "Download a preliminary CSV summary of the selected system.",
    )

    if ss["cost_requirements"]:

        saved = ss["cost_requirements"]

        quote_data = pd.DataFrame([
            {
                "Customer Name": site_info.get(
                    "customer_name",
                    ss["customer_name"],
                ),
                "Property Address": site_info.get("address", ""),
                "City": site_info.get("city", ""),
                "System Capacity (kW)": saved["capacity"],
                "Panel Type": saved["panel_type"],
                "Inverter Type": saved["inverter_type"],
                "Installation Type": saved["installation_type"],
                "Equipment Cost (PKR)": saved["equipment_cost"],
                "Installation Cost (PKR)": saved["installation_cost"],
                "Total Estimate (PKR)": saved["total_cost"],
            }
        ])

        with st.container(border=True):

            st.write(
                f"**Prepared for:** "
                f"{site_info.get('customer_name', ss['customer_name'])}"
            )

            st.write(
                f"**Property:** "
                f"{site_info.get('address', 'Not provided')}, "
                f"{site_info.get('city', 'Not provided')}"
            )

            st.download_button(
                "Download quotation summary (CSV)",
                data=quote_data.to_csv(index=False).encode("utf-8"),
                file_name="SolarAI_Quotation.csv",
                mime="text/csv",
                type="primary",
                **BTN_FULL,
            )

    else:

        st.info(
            "Save your system requirements first to generate the quotation summary."
        )

    nav_row(
        back="Solar Prediction",
    )


# =========================================================
# FOOTER
# =========================================================

st.write("")

st.caption(
    "SolarAI provides preliminary planning information. "
    "Demonstration figures and sample pricing are not verified AI predictions "
    "or a final quotation."
)
