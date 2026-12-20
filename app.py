
import streamlit as st
import content_generator as cg
import io
import re
from contextlib import redirect_stdout
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, "assets", "versora_logo.png")

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------

st.set_page_config(
    page_title="VERSORA AI",
    page_icon="D:/VERSORA_MARKETING_AI/assets/versora_logo.png",
    layout="wide"
)


# ---------------------------------
# GLOSSY PURPLE DESIGN
# ---------------------------------

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at top left, #512080 0%, transparent 40%),
        radial-gradient(ellipse at bottom right, #38105c 0%, transparent 40%),
        linear-gradient(135deg, #160024, #240039, #170027);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #210033, #351052);
    border-right: 1px solid rgba(220, 170, 255, 0.2);
}

h1, h2, h3, p, label {
    color: #ffffff !important;
}

.main-title {
    font-size: 43px;
    font-weight: 800;
    background: linear-gradient(90deg, #ffffff, #d9a8ff, #a855f7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #d9b8f5;
    font-size: 16px;
}

.glass-card {
    background: rgba(255, 255, 255, 0.08);
    border: 1px solid rgba(220, 170, 255, 0.25);
    border-radius: 18px;
    padding: 22px;
    margin: 12px 0;
    box-shadow: 0 8px 30px rgba(0, 0, 0, 0.25);
    backdrop-filter: blur(15px);
}

.variation-title {
    color: #e4baff;
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 12px;
}

div.stButton > button {
    background: linear-gradient(120deg, #9d4edd, #6a1b9a);
    color: white;
    border: 1px solid rgba(255,255,255,0.2);
    border-radius: 12px;
    padding: 10px 18px;
    font-weight: 700;
    transition: 0.3s ease;
    box-shadow: 0 0 15px rgba(157, 78, 221, 0.35);
}

div.stButton > button:hover {
    background: linear-gradient(120deg, #c77dff, #9d4edd);
    color: white;
    box-shadow: 0 0 25px rgba(199, 125, 255, 0.65);
    border-color: #e0aaff;
}

div.stFormSubmitButton > button {
    background: linear-gradient(120deg, #b45cff, #7827b5);
    color: white;
    border-radius: 12px;
    font-weight: 800;
}

input, textarea {
    border-radius: 10px !important;
}

[data-testid="stExpander"] {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(220,170,255,0.2);
    border-radius: 14px;
}

[data-testid="stMetric"] {
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(220,170,255,0.2);
    border-radius: 15px;
    padding: 15px;
}

.stCaption {
    color: #d9b8f5 !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# SESSION STATE
# ---------------------------------

defaults = {
    "content": None,
    "category": None,
    "business": "",
    "service": "SEO Services",
    "audience": "Small Business Owners",
    "objective": "Lead Generation",
    "platform": "Instagram",
    "quality_report": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ---------------------------------
# HELPER FUNCTIONS
# ---------------------------------

def run_quality_check(content):

    output = io.StringIO()

    with redirect_stdout(output):
        cg.check_content_quality(content)

    return output.getvalue()


def extract_variations(content):

    pattern = r"(?=^VARIATION\s*[123]\s*[-:–])"

    parts = re.split(
        pattern,
        content,
        flags=re.IGNORECASE | re.MULTILINE
    )

    variations = [
        part.strip()
        for part in parts
        if re.match(
            r"^VARIATION\s*[123]\s*[-:–]",
            part.strip(),
            re.IGNORECASE
        )
    ]

    if variations:
        return variations

    return [content]


# ---------------------------------
# SIDEBAR
# ---------------------------------

with st.sidebar:

    st.image(
        LOGO_PATH,
        use_container_width=True
    )
    st.divider()

    st.markdown("### ✨ Dashboard")
    st.markdown("Generate AI-powered marketing content.")

    st.markdown("### 🤖 AI Features")

    st.markdown("""
    - ML Category Prediction
    - Gemini Content Generation
    - Three Content Variations
    - Content Regeneration
    - Quality Checking
    """)

    st.divider()

    st.caption("VERSORA AI | Version 1.0")


# ---------------------------------
# HEADER
# ---------------------------------

st.markdown(
    '<div class="main-title">VERSORA AI ✨</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your Intelligent AI-Powered Marketing Content Studio</div>',
    unsafe_allow_html=True
)

st.write("")

st.markdown(
    '<div class="glass-card">'
    '<h3>Welcome to VERSORA AI 💜</h3>'
    '<p>Generate professional marketing content for your digital agency '
    'services using Machine Learning and Gemini AI.</p>'
    '</div>',
    unsafe_allow_html=True
)


# ---------------------------------
# USER INPUTS
# ---------------------------------

st.header("✦ Business Information")

with st.form("content_form"):

    business = st.text_input(
        "Business Name",
        value=st.session_state.business,
        placeholder="e.g. Nigars Digital Agency"
    )

    col1, col2 = st.columns(2)

    with col1:

        service = st.selectbox(
            "Digital Service",
            [
                "SEO Services",
                "Shopify Store Development",
                "Website Development",
                "Social Media Marketing",
                "Graphic Designing",
                "Video Editing",
                "Content Writing",
                "Amazon Services",
                "Digital Marketing"
            ],
            index=[
                "SEO Services",
                "Shopify Store Development",
                "Website Development",
                "Social Media Marketing",
                "Graphic Designing",
                "Video Editing",
                "Content Writing",
                "Amazon Services",
                "Digital Marketing"
            ].index(st.session_state.service)
        )

        audience_options = [
            "Small Business Owners",
            "Startups",
            "E-commerce Businesses",
            "Entrepreneurs",
            "Established Companies"
        ]

        audience = st.selectbox(
            "Target Audience",
            audience_options,
            index=audience_options.index(st.session_state.audience)
        )

    with col2:

        objective_options = [
            "Lead Generation",
            "Brand Awareness",
            "Engagement",
            "Promotion"
        ]

        objective = st.selectbox(
            "Marketing Objective",
            objective_options,
            index=objective_options.index(st.session_state.objective)
        )

        platform_options = [
            "Instagram",
            "Facebook",
            "LinkedIn",
            "TikTok"
        ]

        platform = st.selectbox(
            "Social Media Platform",
            platform_options,
            index=platform_options.index(st.session_state.platform)
        )

    generate_button = st.form_submit_button(
        "✨ Generate Marketing Content",
        use_container_width=True
    )


# ---------------------------------
# GENERATE CONTENT
# ---------------------------------

if generate_button:

    if not business.strip():

        st.error("Please enter your business name.")

    else:

        st.session_state.business = business
        st.session_state.service = service
        st.session_state.audience = audience
        st.session_state.objective = objective
        st.session_state.platform = platform

        try:

            with st.spinner("VERSORA AI is creating your content..."):

                category, content = cg.generate_content(
                    business,
                    service,
                    audience,
                    objective,
                    platform
                )

                st.session_state.category = category
                st.session_state.content = content

                st.session_state.quality_report = (
                    run_quality_check(content)
                )

            st.success("Your marketing content is ready! 💜")

        except Exception as e:

            st.error(f"Generation failed: {e}")


# ---------------------------------
# DISPLAY GENERATED CONTENT
# ---------------------------------

if st.session_state.content:

    st.divider()

    st.header("✦ Your Generated Content")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Predicted Category",
            st.session_state.category or "N/A"
        )

    with col2:
        st.metric(
            "Platform",
            st.session_state.platform
        )

    with col3:
        st.metric(
            "Variations",
            "3"
        )

    st.write("")

    variations = extract_variations(
        st.session_state.content
    )

    names = [
        "Professional",
        "Creative",
        "Persuasive"
    ]

    for index, variation in enumerate(variations):

        name = (
            names[index]
            if index < len(names)
            else f"Variation {index + 1}"
        )

        st.markdown(
            f'<div class="glass-card">'
            f'<div class="variation-title">'
            f'✨ Variation {index + 1} — {name}'
            f'</div></div>',
            unsafe_allow_html=True
        )

        st.markdown(variation)

        st.download_button(
            label=f"⬇ Download {name} Variation",
            data=variation,
            file_name=f"versora_{name.lower()}_content.txt",
            mime="text/plain",
            key=f"download_{index}"
        )

        st.write("")


    # ---------------------------------
    # REGENERATION
    # ---------------------------------

    st.divider()

    st.header("✦ Customize Your Content")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🔄 Regenerate All Variations",
            use_container_width=True
        ):

            try:

                with st.spinner("Creating fresh variations..."):

                    category, content = cg.generate_content(
                        st.session_state.business,
                        st.session_state.service,
                        st.session_state.audience,
                        st.session_state.objective,
                        st.session_state.platform,
                        previous_content=st.session_state.content
                    )

                    st.session_state.category = category
                    st.session_state.content = content

                    st.session_state.quality_report = (
                        run_quality_check(content)
                    )

                st.rerun()

            except Exception as e:

                st.error(f"Regeneration failed: {e}")


    with col2:

        selected_variation = st.selectbox(
            "Select Variation to Regenerate",
            [
                "Professional",
                "Creative",
                "Persuasive"
            ],
            key="selected_variation"
        )

        if st.button(
            "✨ Regenerate Selected Variation",
            use_container_width=True
        ):

            try:

                variation_number = {
                    "Professional": 1,
                    "Creative": 2,
                    "Persuasive": 3
                }[selected_variation]

                with st.spinner("Creating a fresh variation..."):

                    new_variation = cg.generate_single_variation(
                        st.session_state.business,
                        st.session_state.service,
                        st.session_state.audience,
                        st.session_state.objective,
                        st.session_state.platform,
                        st.session_state.category,
                        variation_number,
                        previous_content=st.session_state.content
                    )

                    updated_content = cg.replace_variation(
                        st.session_state.content,
                        new_variation,
                        variation_number
                    )

                    st.session_state.content = updated_content

                    st.session_state.quality_report = (
                        run_quality_check(updated_content)
                    )

                st.rerun()

            except Exception as e:

                st.error(f"Regeneration failed: {e}")


    # ---------------------------------
    # QUALITY REPORT
    # ---------------------------------

    st.divider()

    with st.expander("✅ View Content Quality Report"):

        st.code(
            st.session_state.quality_report,
            language="text"
        )


    # ---------------------------------
    # SAVE FINAL CONTENT
    # ---------------------------------

    st.divider()

    if st.button(
        "💜 Save Final Content",
        type="primary",
        use_container_width=True
    ):

        try:

            output = io.StringIO()

            with redirect_stdout(output):
                cg.save_content(st.session_state.content)

            st.success("Final content saved successfully!")

            st.code(output.getvalue())

        except Exception as e:

            st.error(f"Could not save content: {e}")


# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.markdown(
    "<p style='text-align:center;color:#d9b8f5;'>"
    "💜 VERSORA AI | Intelligent Marketing Content Generation"
    "</p>",
    unsafe_allow_html=True
)
