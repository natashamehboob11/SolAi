
import inspect
from urllib.parse import quote_plus

import pandas as pd
import plotly.express as px
import streamlit as st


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
# DESIGN SYSTEM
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
    color: white;
}

.step-active {
    border-color: var(--forest);
    color: var(--forest);
    box-shadow: 0 0 0 3px rgba(21,150,106,0.14);
}

.step-active .step-marker {
    background: var(--forest);
    color: white;
}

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
    color: white;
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

.st-key-hero {
    background-color: var(--forest);
    border-radius: 16px;
    padding: 2.2rem 2.4rem;
}

.st-key-hero .hero-title {
    color: white;
    font-size: 2.5rem;
    font-weight: 800;
    line-height: 1.15;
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
    color: white;
    font-weight: 700;
    margin-bottom: 0.4rem;
}

.st-key-hero ul {
    color: #C9DDD3;
    padding-left: 1.1rem;
    line-height: 1.9;
}

.st-key-hero .stButton > button {
    background-color: var(--amber);
    border-color: var(--amber);
}

.st-key-hero .stButton > button p {
    color: var(--forest) !important;
    font-weight: 700;
}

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

.stButton > button {
    border-radius: 8px;
    min-height: 44px;
    font-weight: 600;
    border: 1px solid #D5E2DA;
}

.stButton > button[kind="primary"] {
    background-color: var(--emerald);
    border-color: var(--emerald);
    color: white;
}

.stButton > button[kind="primary"]:hover {
    background-color: var(--emerald-dark);
    border-color: var(--emerald-dark);
}

div[data-baseweb="input"],
div[data-baseweb="base-input"],
div[data-baseweb="select"] > div {
    background-color: white !important;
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
ss.setdefault("roof_images", [])
ss.setdefault("roof_results", {})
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
    ("Site assessment", "Location and electricity consumption"),
    ("Roof analysis", "Roof space and shading"),
    ("Solar prediction", "Generation and savings"),
    ("Cost estimation", "Equipment and quotation"),
]

PROPERTY_TO_INSTALLATION = {
    "House": "Residential",
    "Commercial": "Commercial",
    "Industrial": "Industrial",
}


# =========================================================
# HELPERS
# =========================================================

def navigate(target):
    ss["page"] = target


def reset_data():
    ss["site_info"] = {}
    ss["roof_images"] = []
    ss["roof_results"] = {}
    ss["cost_requirements"] = {}


def workflow_progress():
    return {
        1: bool(ss["site_info"]),
        2: bool(ss["roof_images"]),
        3: bool(ss["site_info"]),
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
        f'</div>',
        unsafe_allow_html=True,
    )


def show_google_map(address, city):
    search_location = f"{address}, {city}".strip(", ")
    encoded_location = quote_plus(search_location)

    map_url = (
        "https://maps.google.com/maps"
        f"?q={encoded_location}&t=&z=15&ie=UTF8&iwloc=&output=embed"
    )

    components_url = map_url

    st.components.v1.iframe(
        src=components_url,
        height=450,
        scrolling=False,
    )


def property_overview(site_info):
    with st.container(border=True):
        if site_info:
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Location",
                site_info.get("city", "Not provided"),
            )

            col2.metric(
                "Property type",
                site_info.get("property_type", "Not provided"),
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
                "No property details yet. Complete the Site Assessment first."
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
                disabled=forward_disabled,
                key=f"next_{forward}",
                **BTN_FULL,
            )


def demo_capacity(monthly_units):
    """
    Illustrative frontend calculation only.
    Assumes approximately 120 kWh monthly production per installed kW.
    Replace with the project's approved calculation/model.
    """
    if monthly_units <= 0:
        return 0.0

    return round(monthly_units / 120, 2)


def get_recommended_capacity():
    site = ss["site_info"]
    roof = ss["roof_results"]

    if roof.get("refined_capacity"):
        return float(roof["refined_capacity"])

    if site.get("minimum_capacity"):
        return float(site["minimum_capacity"])

    return 0.0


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
    (
        "Site assessment",
        _done[1],
        "Saved" if _done[1] else "Not started",
    ),
    (
        "Roof images",
        _done[2],
        f'{len(ss["roof_images"])} saved'
        if _done[2] else "Not started",
    ),
    (
        "Solar prediction",
        _done[3],
        "Ready for model" if _done[3] else "Awaiting input",
    ),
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

            st.button(
                "Start site assessment",
                type="primary",
                on_click=navigate,
                args=("Site Assessment",),
                key="hero_start",
            )

        with col2:
            st.markdown(
                '<div class="ready-title">Have these ready</div>'
                "<ul>"
                "<li>Your property address</li>"
                "<li>A recent electricity bill</li>"
                "<li>Photos of your roof</li>"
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
        st.markdown("**AI-assisted roof assessment**")
        st.write(
            "Provide roof photographs to support available-area "
            "and shading analysis."
        )

    with col3:
        st.markdown("**Production and cost insights**")
        st.write(
            "Review expected solar production and prepare "
            "an equipment-based installation estimate."
        )


# =========================================================
# TASK 1 — SITE ASSESSMENT
# =========================================================

elif page == "Site Assessment":

    page_header(
        "Site Assessment",
        "Select your property location and provide electricity consumption details.",
        step=1,
    )

    saved_info = ss["site_info"]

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

            saved_property = saved_info.get(
                "property_type",
                "House",
            )

            property_type = st.selectbox(
                "Property type",
                property_options,
                index=property_options.index(saved_property),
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
        "Installation location",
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
                f"Average electricity rate: "
                f"Rs. {monthly_bill / monthly_units:,.2f} per unit."
            )

    st.write("")

    section_heading(
        "Electricity bill upload",
        "Upload a recent electricity bill for the assessment interface.",
    )

    with st.container(border=True):

        bill_file = st.file_uploader(
            "Upload electricity bill (PDF or image)",
            type=["pdf", "jpg", "jpeg", "png"],
            key="bill_uploader",
        )

        if bill_file:
            st.success(f"Selected file: {bill_file.name}")

            if bill_file.type == "application/pdf":
                st.caption("PDF document selected.")
            else:
                st.caption("Image document selected.")

        elif saved_info.get("bill_filename"):
            st.caption(
                f'Previously saved: {saved_info["bill_filename"]}'
            )

    st.write("")

    section_heading(
        "Site capacity information",
        "Provide the estimated installation capacity available at your property.",
    )

    with st.container(border=True):

        available_capacity = st.number_input(
            "Available installation capacity (kW)",
            min_value=0.0,
            max_value=1000.0,
            value=float(saved_info.get("available_capacity", 10.0)),
            step=0.5,
            help="Enter the estimated capacity available at the site. This is a frontend input for demonstration.",
        )

        st.caption(
            "In the final system, this value will be informed by site and roof assessment."
        )

    st.write("")

    if st.button(
        "Save and assess property",
        type="primary",
        **BTN_FULL,
    ):

        problems = []

        if not city.strip():
            problems.append("city")

        if not address.strip():
            problems.append("property address")

        if monthly_bill <= 0:
            problems.append("monthly bill")

        if monthly_units <= 0:
            problems.append("monthly consumption")

        if not bill_file and not saved_info.get("bill_filename"):
            problems.append("electricity bill upload")

        if available_capacity <= 0:
            problems.append("available installation capacity")

        if problems:
            st.error(
                "Please complete: " + ", ".join(problems) + "."
            )

        else:

            minimum_capacity = demo_capacity(monthly_units)

            ss["site_info"] = {
                "city": city.strip(),
                "property_type": property_type,
                "address": address.strip(),
                "monthly_bill": monthly_bill,
                "monthly_units": monthly_units,
                "available_capacity": available_capacity,
                "minimum_capacity": minimum_capacity,
                "bill_filename": (
                    bill_file.name
                    if bill_file
                    else saved_info.get("bill_filename", "")
                ),
            }

            st.success("Site assessment saved successfully.")

    if ss["site_info"]:

        site = ss["site_info"]

        st.write("")

        section_heading(
            "Site assessment results",
            "Illustrative frontend results based on the entered information.",
        )

        with st.container(border=True):

            st.markdown(
                badge("Demonstration calculation", "pending"),
                unsafe_allow_html=True,
            )

            st.write("")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Minimum viable capacity",
                f'{site["minimum_capacity"]:.2f} kW',
            )

            col2.metric(
                "Available site capacity",
                f'{site["available_capacity"]:.2f} kW',
            )

            col3.metric(
                "Monthly consumption",
                f'{site["monthly_units"]:,} kWh',
            )

            if site["available_capacity"] >= site["minimum_capacity"]:
                st.success(
                    "The entered site capacity is sufficient for the "
                    "illustrative minimum capacity estimate."
                )
            else:
                st.warning(
                    "The entered available capacity is below the "
                    "illustrative minimum capacity estimate."
                )

            st.caption(
                "The minimum capacity uses a simplified demonstration "
                "assumption of 120 kWh monthly generation per kW. "
                "It is not an engineering recommendation or an AI result."
            )

    nav_row(
        back="Home",
        forward="Roof Analysis",
        forward_disabled=not ss["site_info"],
    )


# =========================================================
# TASK 2 — ROOF ANALYSIS
# =========================================================

elif page == "Roof Analysis":

    page_header(
        "Roof Analysis",
        "Upload roof photographs to review available space, obstacles and shading.",
        step=2,
    )

    site_info = ss["site_info"]

    section_heading(
        "Property overview",
        "Information from your site assessment.",
    )

    property_overview(site_info)

    st.write("")

    section_heading(
        "Upload roof photographs",
        "Upload multiple clear photographs from different angles.",
    )

    col_main, col_tips = st.columns(
        [1.7, 1],
        gap="large",
    )

    with col_main:

        with st.container(border=True):

            uploaded_images = st.file_uploader(
                "Select roof photos",
                type=["jpg", "jpeg", "png"],
                accept_multiple_files=True,
                key="roof_uploader",
            )

            if uploaded_images:

                gallery = [
                    {
                        "name": file.name,
                        "data": file.getvalue(),
                    }
                    for file in uploaded_images
                ]

                st.caption(
                    f"{len(gallery)} photo(s) selected."
                )

            else:
                gallery = ss["roof_images"]

                if gallery:
                    st.caption(
                        f'{len(gallery)} saved photo(s).'
                    )

            if gallery:

                preview_columns = st.columns(3)

                for index, image in enumerate(gallery):
                    with preview_columns[index % 3]:
                        st.image(
                            image["data"],
                            caption=image["name"],
                            **IMG_FULL,
                        )

    with col_tips:

        with st.container(border=True):

            st.subheader("Photo tips")

            st.markdown(
                '<ul class="tip-list">'
                "<li>Capture the complete roof surface</li>"
                "<li>Include water tanks and vents</li>"
                "<li>Include nearby trees and buildings</li>"
                "<li>Take photos in daylight</li>"
                "<li>Capture multiple angles</li>"
                "</ul>",
                unsafe_allow_html=True,
            )

    st.write("")

    section_heading(
        "Roof assessment information",
        "These fields demonstrate the intended roof-analysis results interface.",
    )

    with st.container(border=True):

        st.markdown(
            badge("Sample assessment inputs", "pending"),
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns(2)

        with col1:
            roof_area = st.number_input(
                "Estimated total roof area (m²)",
                min_value=0.0,
                max_value=100000.0,
                value=float(
                    ss["roof_results"].get("roof_area", 150.0)
                ),
                step=5.0,
            )

            shading_level = st.selectbox(
                "Observed shading level",
                ["Low", "Moderate", "High"],
                index=["Low", "Moderate", "High"].index(
                    ss["roof_results"].get("shading", "Moderate")
                ),
            )

        with col2:
            obstacle_level = st.selectbox(
                "Roof obstacles",
                ["Few", "Moderate", "Many"],
                index=["Few", "Moderate", "Many"].index(
                    ss["roof_results"].get("obstacles", "Moderate")
                ),
            )

            roof_type = st.selectbox(
                "Roof type",
                [
                    "Concrete roof",
                    "Metal roof",
                    "Tile roof",
                    "Other",
                ],
                index=[
                    "Concrete roof",
                    "Metal roof",
                    "Tile roof",
                    "Other",
                ].index(
                    ss["roof_results"].get(
                        "roof_type",
                        "Concrete roof",
                    )
                ),
            )

    st.write("")

    if st.button(
        "Save roof assessment",
        type="primary",
        **BTN_FULL,
    ):

        if not uploaded_images and not ss["roof_images"]:
            st.error("Upload at least one roof photo first.")

        elif roof_area <= 0:
            st.error("Enter a valid roof area.")

        else:

            if uploaded_images:
                ss["roof_images"] = [
                    {
                        "name": file.name,
                        "data": file.getvalue(),
                        "type": file.type,
                    }
                    for file in uploaded_images
                ]

            shading_factor = {
                "Low": 1.0,
                "Moderate": 0.85,
                "High": 0.65,
            }[shading_level]

            obstacle_factor = {
                "Few": 1.0,
                "Moderate": 0.85,
                "Many": 0.70,
            }[obstacle_level]

            usable_area = (
                roof_area
                * 0.75
                * shading_factor
                * obstacle_factor
            )

            area_capacity = usable_area / 5.5

            site_capacity = (
                float(site_info.get("available_capacity", 0))
                if site_info else area_capacity
            )

            refined_capacity = min(
                area_capacity,
                site_capacity,
            )

            ss["roof_results"] = {
                "roof_area": roof_area,
                "shading": shading_level,
                "obstacles": obstacle_level,
                "roof_type": roof_type,
                "usable_area": round(usable_area, 2),
                "refined_capacity": round(refined_capacity, 2),
            }

            st.success("Roof assessment information saved.")

    if ss["roof_results"]:

        roof = ss["roof_results"]

        st.write("")

        section_heading(
            "Roof assessment results",
            "Illustrative results based on the selected assessment inputs.",
        )

        with st.container(border=True):

            st.markdown(
                badge("Demonstration assessment", "pending"),
                unsafe_allow_html=True,
            )

            st.write("")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total roof area",
                f'{roof["roof_area"]:,.1f} m²',
            )

            col2.metric(
                "Estimated usable area",
                f'{roof["usable_area"]:,.1f} m²',
            )

            col3.metric(
                "Refined solar capacity",
                f'{roof["refined_capacity"]:,.2f} kW',
            )

            st.write("")

            col1, col2, col3 = st.columns(3)

            col1.metric("Shading level", roof["shading"])
            col2.metric("Roof obstacles", roof["obstacles"])
            col3.metric("Roof type", roof["roof_type"])

            st.caption(
                "The usable-area and capacity figures are simplified "
                "demonstration calculations, not AI image-analysis results."
            )

    st.write("")

    action_col, clear_col = st.columns([3, 1])

    with action_col:
        if st.button(
            "Save roof photos",
            **BTN_FULL,
        ):

            if uploaded_images:
                ss["roof_images"] = [
                    {
                        "name": file.name,
                        "data": file.getvalue(),
                        "type": file.type,
                    }
                    for file in uploaded_images
                ]
                st.success("Roof photos saved successfully.")

            elif ss["roof_images"]:
                st.success("Previously saved roof photos are available.")

            else:
                st.error("Upload roof photos first.")

    with clear_col:
        st.button(
            "Remove photos",
            on_click=lambda: ss.update(
                roof_images=[],
                roof_results={},
            ),
            disabled=not ss["roof_images"],
            key="clear_roof",
            **BTN_FULL,
        )

    nav_row(
        back="Site Assessment",
        forward="Solar Prediction",
        forward_disabled=not ss["roof_images"],
    )


# =========================================================
# TASK 3 — SOLAR PREDICTION
# =========================================================

elif page == "Solar Prediction":

    page_header(
        "Solar Prediction",
        "Explore expected solar production, electricity savings and system performance.",
        step=3,
    )

    site_info = ss["site_info"]

    property_overview(site_info)

    st.write("")

    capacity = get_recommended_capacity()

    if capacity <= 0:
        capacity = 5.0

    # Illustrative generation values, not model predictions.
    monthly_generation = [
        105, 115, 130, 140,
        150, 145, 140, 135,
        125, 115, 105, 100,
    ]

    months = [
        "Jan", "Feb", "Mar", "Apr",
        "May", "Jun", "Jul", "Aug",
        "Sep", "Oct", "Nov", "Dec",
    ]

    generation_values = [
        round(value * capacity, 2)
        for value in monthly_generation
    ]

    average_generation = sum(generation_values) / 12

    monthly_bill = site_info.get("monthly_bill", 0)

    estimated_savings = (
        monthly_bill * 0.65
        if monthly_bill
        else 0
    )

    estimated_system_cost = capacity * 180000

    estimated_payback = (
        estimated_system_cost / (estimated_savings * 12)
        if estimated_savings > 0
        else 0
    )

    section_heading(
        "Solar performance summary",
        "Illustrative performance figures for the selected system capacity.",
    )

    with st.container(border=True):

        st.markdown(
            badge("Demonstration data — model not connected", "pending"),
            unsafe_allow_html=True,
        )

        st.write("")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Recommended capacity",
            f"{capacity:.2f} kW",
        )

        col2.metric(
            "Average monthly generation",
            f"{average_generation:,.0f} kWh",
        )

        col3.metric(
            "Estimated monthly savings",
            f"Rs. {estimated_savings:,.0f}",
        )

        col4.metric(
            "Estimated payback",
            f"{estimated_payback:.1f} years"
            if estimated_payback > 0
            else "Not available",
        )

        st.caption(
            "These values are illustrative frontend calculations. "
            "They are not actual AI predictions or financial quotations."
        )

    st.write("")

    section_heading(
        "Monthly solar production",
        "Illustrative monthly energy generation.",
    )

    production_df = pd.DataFrame({
        "Month": months,
        "Generation (kWh)": generation_values,
    })

    with st.container(border=True):

        monthly_chart = px.bar(
            production_df,
            x="Month",
            y="Generation (kWh)",
            title="Monthly solar generation",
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

        monthly_chart.update_traces(
            marker_color="#15966A",
            marker_line_width=0,
        )

        st.plotly_chart(
            monthly_chart,
            width="stretch",
        )

    st.write("")

    section_heading(
        "Daily generation profile",
        "Illustrative solar generation throughout a typical day.",
    )

    daily_hours = list(range(6, 19))

    daily_base = [
        0.2, 0.7, 1.5, 2.4, 3.2,
        3.8, 4.0, 3.7, 3.0, 2.2,
        1.3, 0.6, 0.1,
    ]

    daily_values = [
        round(value * capacity / 5, 2)
        for value in daily_base
    ]

    daily_data = pd.DataFrame({
        "Hour": daily_hours,
        "Generation (kW)": daily_values,
    })

    with st.container(border=True):

        daily_chart = px.area(
            daily_data,
            x="Hour",
            y="Generation (kW)",
            title="Daily solar generation profile",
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

        daily_chart.update_traces(
            line_color="#15966A",
            fillcolor="rgba(21,150,106,0.20)",
        )

        st.plotly_chart(
            daily_chart,
            width="stretch",
        )

    st.write("")

    section_heading(
        "Energy and savings insights",
        "Understand the main performance indicators.",
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.subheader("Electricity bill savings")
            st.write(
                "Solar generation can reduce the amount of electricity "
                "purchased from the grid. Actual savings depend on "
                "consumption, tariffs and system performance."
            )

    with col2:
        with st.container(border=True):
            st.subheader("Investment recovery")
            st.write(
                "The payback estimate compares the initial system cost "
                "with estimated electricity savings over time."
            )

    nav_row(
        back="Roof Analysis",
        forward="Cost Estimation",
    )


# =========================================================
# TASK 4 — COST ESTIMATION
# =========================================================

elif page == "Cost Estimation":

    page_header(
        "Cost Estimation",
        "Configure your solar system and review an illustrative installation quotation.",
        step=4,
    )

    site_info = ss["site_info"]
    saved_cost = ss["cost_requirements"]

    property_overview(site_info)

    st.write("")

    section_heading(
        "System configuration",
        "Select the main requirements for your solar installation.",
    )

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:

            recommended = get_recommended_capacity()

            capacity = st.number_input(
                "System capacity (kW)",
                min_value=0.0,
                max_value=1000.0,
                value=float(
                    saved_cost.get(
                        "capacity",
                        recommended if recommended > 0 else 5.0,
                    )
                ),
                step=0.5,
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
                index=panel_options.index(saved_panel),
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
                index=inverter_options.index(saved_inverter),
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
                index=installation_options.index(saved_installation),
            )

    st.write("")

    section_heading(
        "Equipment and market pricing",
        "Illustrative rates for the quotation interface. Replace with the Excel/RAG pricing database.",
    )

    with st.container(border=True):

        st.markdown(
            badge("Sample rates — not live market prices", "pending"),
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns(2)

        with col1:
            panel_rate = st.number_input(
                "Panel and equipment rate (Rs. per kW)",
                min_value=0,
                value=110000,
                step=5000,
                key="panel_rate",
            )

            inverter_rate = st.number_input(
                "Inverter cost (Rs.)",
                min_value=0,
                value=120000,
                step=5000,
                key="inverter_rate",
            )

        with col2:
            structure_rate = st.number_input(
                "Mounting structure rate (Rs. per kW)",
                min_value=0,
                value=15000,
                step=1000,
                key="structure_rate",
            )

            installation_rate = st.number_input(
                "Installation rate (Rs. per kW)",
                min_value=0,
                value=12000,
                step=1000,
                key="installation_rate",
            )

    equipment_cost = capacity * panel_rate
    structure_cost = capacity * structure_rate
    installation_cost = capacity * installation_rate
    inverter_cost = inverter_rate

    total_cost = (
        equipment_cost
        + structure_cost
        + installation_cost
        + inverter_cost
    )

    st.write("")

    section_heading(
        "Estimated installation quotation",
        "A sample itemized quotation based on the selected configuration.",
    )

    with st.container(border=True):

        st.markdown(
            badge("Illustrative quotation", "pending"),
            unsafe_allow_html=True,
        )

        st.write("")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Equipment cost",
            f"Rs. {equipment_cost:,.0f}",
        )

        col2.metric(
            "Installation cost",
            f"Rs. {installation_cost:,.0f}",
        )

        col3.metric(
            "Total estimate",
            f"Rs. {total_cost:,.0f}",
        )

        st.divider()

        quotation_df = pd.DataFrame({
            "Item": [
                "Solar panels and equipment",
                "Inverter",
                "Mounting structure",
                "Installation and labour",
            ],
            "Configuration": [
                f"{capacity:.2f} kW — {panel_type}",
                inverter_type,
                f"{capacity:.2f} kW system",
                installation_type,
            ],
            "Estimated cost (Rs.)": [
                equipment_cost,
                inverter_cost,
                structure_cost,
                installation_cost,
            ],
        })

        st.dataframe(
            quotation_df,
            hide_index=True,
            width="stretch",
            column_config={
                "Estimated cost (Rs.)": st.column_config.NumberColumn(
                    format="Rs. %.2f"
                )
            },
        )

        st.divider()

        st.markdown(
            f"### Total estimated quotation: Rs. {total_cost:,.0f}"
        )

        st.caption(
            "This is a frontend demonstration using editable sample rates. "
            "It is not a supplier quotation or live market-price result."
        )

    st.write("")

    if st.button(
        "Save system requirements",
        type="primary",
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
                "total_cost": total_cost,
            }

            st.success(
                "System requirements and quotation saved successfully."
            )

    nav_row(
        back="Solar Prediction",
    )


# =========================================================
# FOOTER
# =========================================================

st.write("")

st.caption(
    "SolarAI provides preliminary solar planning information. "
    "Displayed assessment, prediction and quotation figures are "
    "demonstration values for the frontend prototype."
)
