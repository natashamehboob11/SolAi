
import streamlit as st
import pandas as pd
import plotly.express as px
import folium
from folium.plugins import Draw
from streamlit_folium import st_folium


# =========================================================
# OPTIONAL BACKEND CONNECTION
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


# =========================================================
# SESSION STATE
# =========================================================

ss = st.session_state

ss.setdefault("page", "Home")
ss.setdefault("site_info", {})
ss.setdefault("roof_polygon", None)
ss.setdefault("roof_coordinates", None)
ss.setdefault("roof_results", {})
ss.setdefault("cost_requirements", {})
ss.setdefault("capacity_result", None)


# =========================================================
# THEME
# =========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --green: #174D38;
    --green-dark: #103827;
    --green-light: #EAF3ED;
    --lime: #B8D88B;
    --cream: #F7F8F3;
    --text: #24352B;
    --muted: #718077;
    --border: #E3EAE3;
}

.stApp {
    background: var(--cream);
    color: var(--text);
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3, h4 {
    font-family: 'Manrope', sans-serif !important;
    color: var(--green-dark);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: var(--green-dark);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] .stButton button {
    background: rgba(255,255,255,0.09);
    border: 1px solid rgba(255,255,255,0.14);
    color: white;
    border-radius: 10px;
    text-align: left;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(255,255,255,0.19);
    border-color: var(--lime);
}

.stButton button {
    background: var(--green);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.2rem;
    font-weight: 600;
}

.stButton button:hover {
    background: var(--green-dark);
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid var(--border);
    padding: 18px;
    border-radius: 14px;
}

.hero {
    background: linear-gradient(120deg, #103827, #246447);
    border-radius: 22px;
    padding: 45px 42px;
    color: white;
    margin-bottom: 28px;
}

.hero h1 {
    color: white !important;
    font-size: 43px;
    font-weight: 800;
}

.hero p {
    color: #E0EDE4;
    font-size: 17px;
    max-width: 650px;
}

.eyebrow {
    color: var(--lime);
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 2px;
}

.section-card, .result-card, .workflow-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 18px;
}

.workflow-card {
    min-height: 145px;
}

.workflow-number {
    color: #739C79;
    font-size: 12px;
    font-weight: 800;
}

.info-card {
    background: var(--green-light);
    border: 1px solid #D8E9DC;
    padding: 18px;
    border-radius: 13px;
    margin-bottom: 15px;
}

.small-muted, .result-label {
    color: var(--muted);
    font-size: 13px;
}

.result-value {
    color: var(--green);
    font-size: 27px;
    font-weight: 800;
}

hr {
    border-color: var(--border);
}

</style>
""", unsafe_allow_html=True)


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

PANEL_SPECS = {
    "Monocrystalline": {"wattage": 550, "area": 2.6},
    "Polycrystalline": {"wattage": 450, "area": 2.2},
    "TOPCon": {"wattage": 575, "area": 2.6},
}

MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

GENERATION_PER_KW = [
    105, 115, 130, 140, 150, 145,
    140, 135, 125, 115, 105, 100
]


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def go_to(page):
    ss.page = page


def get_capacity():
    result = ss.get("capacity_result")
    if result and result.get("maximum_capacity_kw"):
        return float(result["maximum_capacity_kw"])
    return 0.0


def get_recommended_capacity():
    result = ss.get("capacity_result")

    if result and result.get("recommended_capacity_kw"):
        return float(result["recommended_capacity_kw"])

    if result and result.get("maximum_capacity_kw"):
        return float(result["maximum_capacity_kw"])

    return 0.0


def save_site_information():
    info = ss.get("site_info", {})

    return bool(
        info.get("customer_name")
        and info.get("address")
        and info.get("city")
        and info.get("monthly_bill", 0) > 0
        and info.get("monthly_units", 0) > 0
    )


def calculate_capacity_from_backend():

    if calculate_roof_capacity is None:
        return None

    polygon = ss.get("roof_coordinates")

    if not polygon:
        return None

    panel_type = ss.site_info.get(
        "panel_type",
        "Monocrystalline"
    )

    specs = PANEL_SPECS[panel_type]

    try:
        result = calculate_roof_capacity(
            polygon_coordinates=polygon,
            panel_wattage=specs["wattage"],
            panel_area=specs["area"],
        )

        if isinstance(result, dict):
            return result

    except Exception as error:
        st.error(f"Capacity calculation failed: {error}")

    return None


def property_overview():

    info = ss.get("site_info", {})

    if not info:
        return

    st.markdown("### Property overview")

    st.caption(
        f"Customer: {info.get('customer_name', 'Not provided')}"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Property",
        info.get("property_type", "Not selected")
    )

    col2.metric(
        "Monthly consumption",
        f"{info.get('monthly_units', 0):,.0f} kWh"
    )

    col3.metric(
        "Monthly bill",
        f"PKR {info.get('monthly_bill', 0):,.0f}"
    )


def workflow_progress():

    completed = 0

    if save_site_information():
        completed += 1

    if ss.get("roof_polygon"):
        completed += 1

    if ss.get("capacity_result"):
        completed += 1

    if ss.get("cost_requirements"):
        completed += 1

    st.progress(completed / 4)
    st.caption(f"{completed} of 4 workflow milestones completed")


def page_header(title, subtitle):

    st.markdown(f"# {title}")

    st.markdown(
        f"<p class='small-muted'>{subtitle}</p>",
        unsafe_allow_html=True
    )


def nav_row(previous_page=None, next_page=None):

    left, right = st.columns(2)

    with left:
        if previous_page:
            if st.button("← Back", use_container_width=True):
                go_to(previous_page)
                st.rerun()

    with right:
        if next_page:
            if st.button("Continue →", use_container_width=True):
                go_to(next_page)
                st.rerun()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        "<h2 style='color:white;margin-bottom:0;'>☀️ SolarAI</h2>",
        unsafe_allow_html=True
    )

    st.caption("Intelligent Solar Planning")
    st.markdown("---")
    st.markdown("### WORKSPACE")

    for page in PAGES:

        if st.button(
            page,
            key=f"nav_{page}",
            use_container_width=True
        ):
            go_to(page)
            st.rerun()

    st.markdown("---")
    st.markdown("### PROJECT PROGRESS")

    workflow_progress()

    st.markdown("---")
    st.caption("SolarAI | Frontend Prototype")


# =========================================================
# HOME
# =========================================================

if ss.page == "Home":

    customer_name = ss.site_info.get("customer_name", "")

    greeting = (
        f"Welcome back, {customer_name}."
        if customer_name else
        "Plan Your Solar Future."
    )

    st.markdown(f"""
    <div class="hero">
        <div class="eyebrow">SMART ENERGY SOLUTIONS</div>
        <h1>{greeting}</h1>
        <p>
            Make smarter solar investment decisions with
            property assessment, roof capacity estimation,
            energy predictions and cost planning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Your solar planning journey")

    columns = st.columns(4)

    workflow = [
        ("01", "Site Assessment",
         "Enter customer, property and electricity details."),
        ("02", "Roof Analysis",
         "Draw your roof boundary and select panel technology."),
        ("03", "Solar Prediction",
         "Explore estimated generation and potential savings."),
        ("04", "Cost Estimation",
         "Review an illustrative installation quotation."),
    ]

    for column, item in zip(columns, workflow):

        with column:
            st.markdown(f"""
            <div class="workflow-card">
                <div class="workflow-number">{item[0]}</div>
                <h4>{item[1]}</h4>
                <p class="small-muted">{item[2]}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("## Why SolarAI?")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="section-card">
            <h3>⌖ Site Intelligence</h3>
            <p class="small-muted">
                Collect property details and define roof boundaries
                through an interactive map.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="section-card">
            <h3>⚡ Energy Insights</h3>
            <p class="small-muted">
                Explore projected solar generation and
                potential electricity savings.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="section-card">
            <h3>₹ Cost Planning</h3>
            <p class="small-muted">
                Review an estimated installation quotation.
            </p>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Start Solar Assessment →"):
        go_to("Site Assessment")
        st.rerun()


# =========================================================
# SITE ASSESSMENT
# =========================================================

elif ss.page == "Site Assessment":

    page_header(
        "Start Your Assessment",
        "Begin by uploading your electricity bill or entering your details manually."
    )

    # FIRST ITEM: OPTIONAL BILL UPLOAD

    st.markdown("### 1. Electricity bill")

    st.info(
        "Bill upload is optional. If a bill-reading AI backend is "
        "connected later, it can extract the customer's address and "
        "electricity information. You can also enter everything manually."
    )

    bill_file = st.file_uploader(
        "Upload electricity bill (optional)",
        type=["pdf", "png", "jpg", "jpeg"],
        key="electricity_bill",
        help="Optional electricity bill upload."
    )

    if bill_file:
        st.success(
            f"Selected: {bill_file.name}. "
            "Automatic extraction is awaiting backend integration."
        )

    st.markdown("---")

    # CUSTOMER NAME

    st.markdown("### 2. Customer information")

    customer_name = st.text_input(
        "Customer name",
        value=ss.site_info.get("customer_name", ""),
        placeholder="Enter your full name"
    )

    st.markdown("---")

    # PROPERTY DETAILS

    st.markdown("### 3. Property information")

    col1, col2 = st.columns(2)

    with col1:

        city = st.text_input(
            "City",
            value=ss.site_info.get("city", "Islamabad"),
            placeholder="Enter your city"
        )

        property_type = st.selectbox(
            "Property type",
            ["Residential", "Commercial", "Industrial"],
            index=(
                ["Residential", "Commercial", "Industrial"].index(
                    ss.site_info.get("property_type", "Residential")
                )
                if ss.site_info.get("property_type") in
                ["Residential", "Commercial", "Industrial"]
                else 0
            )
        )

    with col2:

        address = st.text_input(
            "Property address",
            value=ss.site_info.get("address", ""),
            placeholder="Enter your property address"
        )

        panel_type = st.selectbox(
            "Preferred solar panel type",
            list(PANEL_SPECS.keys()),
            index=(
                list(PANEL_SPECS.keys()).index(
                    ss.site_info.get("panel_type", "Monocrystalline")
                )
                if ss.site_info.get("panel_type") in PANEL_SPECS
                else 0
            )
        )

    st.markdown("---")

    # ELECTRICITY INFORMATION

    st.markdown("### 4. Monthly electricity consumption")

    col1, col2 = st.columns(2)

    with col1:

        monthly_bill = st.number_input(
            "Monthly electricity bill (PKR)",
            min_value=0,
            value=int(ss.site_info.get("monthly_bill", 15000)),
            step=1000
        )

    with col2:

        monthly_units = st.number_input(
            "Monthly electricity consumption (kWh)",
            min_value=0,
            value=int(ss.site_info.get("monthly_units", 300)),
            step=10
        )

    st.markdown("---")

    # MAP

    st.markdown("### 5. Locate your property and draw your roof")

    st.caption(
        "Use the polygon or rectangle drawing tool to mark the roof boundary."
    )

    roof_map = folium.Map(
        location=[33.6844, 73.0479],
        zoom_start=16,
        control_scale=True
    )

    Draw(
        export=False,
        draw_options={
            "polyline": False,
            "rectangle": True,
            "polygon": True,
            "circle": False,
            "marker": False,
            "circlemarker": False,
        },
        edit_options={
            "edit": True,
            "remove": True,
        },
    ).add_to(roof_map)

    map_output = st_folium(
        roof_map,
        height=430,
        width=None,
        key="solar_roof_map",
    )

    if map_output and map_output.get("last_active_drawing"):

        drawing = map_output["last_active_drawing"]
        geometry = drawing.get("geometry", {})

        if geometry.get("type") == "Polygon":

            coordinates = geometry.get("coordinates", [[]])[0]

            # Convert GeoJSON [longitude, latitude]
            # to backend [latitude, longitude].

            ss.roof_coordinates = [
                [point[1], point[0]]
                for point in coordinates
            ]

            ss.roof_polygon = drawing
            ss.capacity_result = None

            st.success("Roof boundary captured successfully.")

    if ss.get("roof_coordinates"):

        with st.expander("View saved roof coordinates"):
            st.write(ss.roof_coordinates)

    st.markdown("---")

    # SAVE

    if st.button(
        "Save and assess property",
        use_container_width=True
    ):

        if not customer_name.strip():
            st.error("Please enter the customer's name.")

        elif not address.strip():
            st.error("Please enter the property address.")

        elif not city.strip():
            st.error("Please enter the city.")

        elif monthly_bill <= 0:
            st.error("Please enter the monthly electricity bill.")

        elif monthly_units <= 0:
            st.error("Please enter monthly electricity consumption.")

        else:

            ss.site_info = {
                "customer_name": customer_name.strip(),
                "city": city.strip(),
                "address": address.strip(),
                "property_type": property_type,
                "monthly_bill": monthly_bill,
                "monthly_units": monthly_units,
                "panel_type": panel_type,
                "bill_uploaded": bill_file is not None,
                "bill_filename": (
                    bill_file.name if bill_file else None
                ),
            }

            st.success(
                f"Assessment details saved for {customer_name.strip()}."
            )

            st.info(
                "Your information is saved. "
                "Continue to roof assessment."
            )

    nav_row(
        previous_page="Home",
        next_page="Roof Analysis"
    )


# =========================================================
# ROOF ANALYSIS
# NO IMAGE UPLOAD FEATURE
# =========================================================

elif ss.page == "Roof Analysis":

    page_header(
        "Roof Analysis",
        "Calculate potential solar installation capacity using the roof boundary."
    )

    if not ss.site_info:

        st.warning("Please complete Site Assessment first.")

        if st.button("Go to Site Assessment"):
            go_to("Site Assessment")
            st.rerun()

    else:

        property_overview()

        st.markdown("---")
        st.markdown("### Roof configuration")

        col1, col2 = st.columns(2)

        with col1:

            roof_type = st.selectbox(
                "Roof type",
                [
                    "Flat Concrete Roof",
                    "Metal Roof",
                    "Tiled Roof",
                    "Sloped Roof"
                ]
            )

            shading = st.selectbox(
                "Roof shading",
                ["Low", "Moderate", "High"]
            )

        with col2:

            obstacles = st.selectbox(
                "Roof obstacles",
                [
                    "None",
                    "Few obstacles",
                    "Several obstacles"
                ]
            )

            panel_type = st.selectbox(
                "Solar panel technology",
                list(PANEL_SPECS.keys()),
                index=list(PANEL_SPECS.keys()).index(
                    ss.site_info.get("panel_type", "Monocrystalline")
                )
            )

        ss.site_info["panel_type"] = panel_type

        st.markdown("---")
        st.markdown("### Roof boundary status")

        if ss.get("roof_coordinates"):

            st.success(
                f"Roof boundary captured with "
                f"{len(ss.roof_coordinates)} coordinate points."
            )

        else:

            st.warning(
                "No roof boundary found. Please draw the roof "
                "on the Site Assessment map first."
            )

        st.markdown("---")
        st.markdown("### Installation capacity")

        st.markdown("""
        <div class="info-card">
            <strong>Automatic roof capacity calculation</strong>
            <p class="small-muted">
                The backend will calculate usable roof area, maximum
                panel count and installation capacity using the
                selected panel specifications and roof polygon.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Calculate roof capacity",
            use_container_width=True
        ):

            if not ss.get("roof_coordinates"):

                st.error("Draw your roof boundary before calculating capacity.")

            else:

                with st.spinner("Calculating roof capacity..."):

                    result = calculate_capacity_from_backend()

                if result:

                    ss.capacity_result = result

                    ss.roof_results = {
                        "roof_type": roof_type,
                        "shading": shading,
                        "obstacles": obstacles,
                        "panel_type": panel_type,
                    }

                    st.success("Backend capacity result received.")

                else:

                    st.warning(
                        "Capacity calculation is not available yet. "
                        "The backend function must be connected."
                    )

        result = ss.get("capacity_result")

        if result:

            st.markdown("#### Capacity results")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Roof area",
                f"{result.get('roof_area_sqm', 0):,.2f} m²"
            )

            c2.metric(
                "Maximum panels",
                str(result.get("maximum_panels", "N/A"))
            )

            c3.metric(
                "Maximum capacity",
                f"{result.get('maximum_capacity_kw', 0):,.2f} kW"
            )

            if result.get("usable_area_sqm") is not None:
                st.metric(
                    "Usable roof area",
                    f"{result['usable_area_sqm']:,.2f} m²"
                )

        else:

            st.markdown("""
            <div class="result-card">
                <div class="result-label">Maximum installation capacity</div>
                <div class="result-value">Awaiting backend integration</div>
                <p class="small-muted">
                    The calculated capacity will appear here when
                    the backend function is connected.
                </p>
            </div>
            """, unsafe_allow_html=True)

        ss.roof_results.update({
            "roof_type": roof_type,
            "shading": shading,
            "obstacles": obstacles,
            "panel_type": panel_type,
        })

        nav_row(
            previous_page="Site Assessment",
            next_page="Solar Prediction"
        )


# =========================================================
# SOLAR PREDICTION
# =========================================================

elif ss.page == "Solar Prediction":

    page_header(
        "Solar Prediction",
        "Explore illustrative solar generation and potential savings."
    )

    if not ss.site_info:

        st.warning("Please complete Site Assessment first.")

        if st.button("Go to Site Assessment"):
            go_to("Site Assessment")
            st.rerun()

    else:

        property_overview()

        capacity = get_recommended_capacity()

        if capacity <= 0:

            st.warning(
                "Verified roof capacity is not available. "
                "The charts use an illustrative 5 kW example."
            )

            display_capacity = 5.0

        else:

            display_capacity = capacity

            st.success(
                f"Using backend capacity: {display_capacity:.2f} kW"
            )

        monthly_generation = [
            value * display_capacity
            for value in GENERATION_PER_KW
        ]

        average_generation = sum(monthly_generation) / 12

        monthly_bill = ss.site_info.get("monthly_bill", 0)
        estimated_savings = monthly_bill * 0.65

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "System capacity",
            f"{display_capacity:.2f} kW"
        )

        col2.metric(
            "Average monthly generation",
            f"{average_generation:,.0f} kWh"
        )

        col3.metric(
            "Illustrative monthly savings",
            f"PKR {estimated_savings:,.0f}"
        )

        st.markdown("---")
        st.markdown("### Monthly solar generation")

        generation_df = pd.DataFrame({
            "Month": MONTHS,
            "Generation (kWh)": monthly_generation
        })

        fig = px.bar(
            generation_df,
            x="Month",
            y="Generation (kWh)",
            title="Estimated monthly solar generation"
        )

        fig.update_traces(
            marker_color="#397653",
            marker_line_width=0
        )

        fig.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#24352B"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Daily generation pattern")

        daily_hours = [
            "6 AM", "7 AM", "8 AM", "9 AM",
            "10 AM", "11 AM", "12 PM", "1 PM",
            "2 PM", "3 PM", "4 PM", "5 PM", "6 PM"
        ]

        daily_values = [
            0.1, 0.3, 0.6, 0.9, 1.1, 1.3, 1.4,
            1.3, 1.1, 0.8, 0.5, 0.2, 0.05
        ]

        daily_df = pd.DataFrame({
            "Time": daily_hours,
            "Generation (kWh)": [
                value * display_capacity
                for value in daily_values
            ]
        })

        fig2 = px.area(
            daily_df,
            x="Time",
            y="Generation (kWh)",
            title="Illustrative daily generation curve"
        )

        fig2.update_traces(
            line_color="#397653",
            fillcolor="rgba(91, 150, 105, 0.2)"
        )

        fig2.update_layout(
            plot_bgcolor="white",
            paper_bgcolor="white",
            font_color="#24352B"
        )

        st.plotly_chart(fig2, use_container_width=True)

        st.caption(
            "These are illustrative frontend estimates, not verified "
            "AI predictions. Actual results require location-specific "
            "solar, weather, shading and tariff data."
        )

        nav_row(
            previous_page="Roof Analysis",
            next_page="Cost Estimation"
        )


# =========================================================
# COST ESTIMATION
# =========================================================

elif ss.page == "Cost Estimation":

    customer_name = ss.site_info.get("customer_name", "")

    page_header(
        "Cost Estimation",
        "Prepare your personalized solar installation quotation."
    )

    if not ss.site_info:

        st.warning("Please complete Site Assessment first.")

        if st.button("Go to Site Assessment"):
            go_to("Site Assessment")
            st.rerun()

    else:

        st.markdown(
            f"### Quotation for {customer_name}"
        )

        st.caption(
            f"Property: {ss.site_info.get('address', '')}, "
            f"{ss.site_info.get('city', '')}"
        )

        capacity = get_recommended_capacity()

        if capacity <= 0:

            capacity = 5.0

            st.info(
                "Verified capacity is not available. "
                "The quotation uses an illustrative 5 kW system."
            )

        st.markdown("---")
        st.markdown("### System configuration")

        col1, col2 = st.columns(2)

        with col1:

            system_capacity = st.number_input(
                "System capacity (kW)",
                min_value=1.0,
                max_value=100.0,
                value=float(capacity),
                step=0.5
            )

            panel_type = st.selectbox(
                "Panel type",
                list(PANEL_SPECS.keys()),
                key="cost_panel_type"
            )

        with col2:

            inverter_type = st.selectbox(
                "Inverter type",
                [
                    "On-grid inverter",
                    "Hybrid inverter",
                    "Off-grid inverter"
                ]
            )

            installation_type = st.selectbox(
                "Installation type",
                [
                    "Standard installation",
                    "Premium installation"
                ]
            )

        st.markdown("---")
        st.markdown("### Cost breakdown")

        st.caption(
            "These are sample frontend rates. Replace them with "
            "verified supplier prices before production."
        )

        panel_rate = st.number_input(
            "Panels and equipment rate (PKR/kW)",
            min_value=0,
            value=110000,
            step=5000
        )

        inverter_cost = st.number_input(
            "Inverter cost (PKR)",
            min_value=0,
            value=120000,
            step=5000
        )

        structure_rate = st.number_input(
            "Mounting structure rate (PKR/kW)",
            min_value=0,
            value=15000,
            step=1000
        )

        installation_rate = st.number_input(
            "Installation rate (PKR/kW)",
            min_value=0,
            value=12000,
            step=1000
        )

        equipment_cost = system_capacity * panel_rate
        structure_cost = system_capacity * structure_rate
        installation_cost = system_capacity * installation_rate

        total_cost = (
            equipment_cost
            + inverter_cost
            + structure_cost
            + installation_cost
        )

        st.markdown("---")
        st.markdown("### Personalized quotation")

        quote_df = pd.DataFrame({
            "Customer Name": [
                customer_name,
                customer_name,
                customer_name,
                customer_name,
            ],
            "Property Address": [
                ss.site_info.get("address", ""),
            ] * 4,
            "Description": [
                "Solar panels and equipment",
                "Inverter",
                "Mounting structure",
                "Installation",
            ],
            "Estimated Cost (PKR)": [
                equipment_cost,
                inverter_cost,
                structure_cost,
                installation_cost,
            ]
        })

        st.dataframe(
            quote_df,
            use_container_width=True,
            hide_index=True
        )

        c1, c2 = st.columns(2)

        c1.metric(
            "System capacity",
            f"{system_capacity:.2f} kW"
        )

        c2.metric(
            "Total estimated cost",
            f"PKR {total_cost:,.0f}"
        )

        st.markdown("---")

        st.markdown("""
        <div class="info-card">
            <strong>Quotation information</strong>
            <p class="small-muted">
                This quotation is an illustrative frontend estimate.
                Actual prices depend on equipment brands, installation
                conditions, market rates, taxes and other requirements.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Save quotation",
            use_container_width=True
        ):

            ss.cost_requirements = {
                "customer_name": customer_name,
                "property_address": ss.site_info.get("address", ""),
                "system_capacity": system_capacity,
                "panel_type": panel_type,
                "inverter_type": inverter_type,
                "installation_type": installation_type,
                "total_cost": total_cost,
                "quote": quote_df.to_dict("records"),
            }

            st.success(
                f"Quotation saved for {customer_name}."
            )

        if ss.get("cost_requirements"):

            saved_quote = pd.DataFrame(
                ss.cost_requirements["quote"]
            )

            st.download_button(
                "Download personalized quotation CSV",
                data=saved_quote.to_csv(index=False).encode("utf-8"),
                file_name=(
                    f"SolarAI_Quotation_"
                    f"{customer_name.replace(' ', '_')}.csv"
                ),
                mime="text/csv",
                use_container_width=True
            )

        nav_row(
            previous_page="Solar Prediction",
            next_page=None
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:10px;">
    <p style="color:#718077;font-size:13px;">
        ☀️ SolarAI — Intelligent Solar Planning
    </p>
    <p style="color:#9AA69E;font-size:11px;">
        Frontend prototype | Backend integrations pending
    </p>
</div>
""", unsafe_allow_html=True)
