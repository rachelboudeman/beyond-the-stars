
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Beyond the Stars",
    page_icon="✨",
    layout="wide"
)

# Load product data
@st.cache_data
def load_products():
    return pd.read_csv("product_info.csv")

products = load_products()
products = products[
    products["primary_category"] == "Skincare"
].copy()

# Website navigation
st.sidebar.markdown("## beyond the stars.")
st.sidebar.caption("SKINCARE INTELLIGENCE")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Product Analysis", "Our Method"],
    key="navigation",
    label_visibility="collapsed"
)

st.sidebar.divider()
st.sidebar.caption("Better insights. Better decisions.")


# Homepage
if page == "Home":

    st.markdown("""
    <style>
    .hero {
        background-color: #E7EDE3;
        padding: 55px 40px;
        border-radius: 18px;
        margin-bottom: 25px;
    }
    .eyebrow {
        font-size: 12px;
        letter-spacing: 3px;
        color: #708B75;
        font-weight: 600;
    }
    .hero-title {
        font-family: Georgia, serif;
        font-size: 52px;
        line-height: 1.15;
        font-weight: 400;
        color: #34483D;
        margin: 20px 0;
    }
    .hero-description {
        font-size: 18px;
        line-height: 1.7;
        color: #536458;
        max-width: 650px;
    }
    .feature-card {
        background-color: #E7EDE3;
        padding: 25px;
        border-radius: 14px;
        min-height: 190px;
    }
    .feature-card h3 {
        font-family: Georgia, serif;
        color: #34483D;
        font-weight: 400;
    }
    </style>

    <div class="hero">
        <div class="eyebrow">
            A MORE INFORMED SKINCARE ROUTINE
        </div>
        <div class="hero-title">
            Your skin deserves more<br>
            than a star rating.
        </div>
        <div class="hero-description">
            Discover what real customers are saying,
            beyond the numbers. Explore skincare through
            AI-powered review analysis and make more
            informed decisions about your routine.
        </div>
    </div>
    """, unsafe_allow_html=True)

    def explore_products():
        st.session_state["navigation"] = "Product Analysis"

    st.button(
        "Explore skincare →",
        type="primary",
        on_click=explore_products
    )

    st.write("")

    # Dataset statistics
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Skincare products",
            f"{len(products):,}"
        )

    with col2:
        st.metric(
            "Skincare brands",
            products["brand_name"].nunique()
        )

    with col3:
        st.metric("Rating scale", "1–5 stars")

    st.divider()

    st.markdown("## Discover skincare differently.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">01 / DISCOVER</div>
            <h3>Explore products</h3>
            <p>Browse skincare products across
            your favorite brands and categories.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">02 / UNDERSTAND</div>
            <h3>Beyond the rating</h3>
            <p>Explore how written customer
            experiences compare with numerical
            star ratings.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="eyebrow">03 / DECIDE</div>
            <h3>Shop smarter</h3>
            <p>Make more informed skincare decisions
            by understanding the experiences behind
            customer reviews.</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### The intelligence behind your routine")

    st.write(
        "Beyond the Stars is designed to use natural "
        "language processing and RoBERTa, a transformer "
        "model, to explore the relationship between "
        "written customer reviews and star ratings."
    )

    st.caption(
        "An academic machine learning project. "
        "Not affiliated with Sephora."
    )


# Product analysis page
elif page == "Product Analysis":

    st.title("Explore Skincare")

    products["display_name"] = (
        products["brand_name"].fillna("") + " — " +
        products["product_name"].fillna("")
    )

    selected = st.selectbox(
        "Search for a product or brand",
        sorted(products["display_name"].unique())
    )

    product = products[
        products["display_name"] == selected
    ].iloc[0]

    st.divider()

    st.caption(product["brand_name"])
    st.header(product["product_name"])

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Listed customer rating",
            f'{product["rating"]:.1f} / 5'
        )

    with col2:
        st.metric(
            "Price",
            f'${product["price_usd"]:.2f}'
        )

    with col3:
        st.metric(
            "Listed review count",
            f'{product["reviews"]:,.0f}'
        )

    st.divider()

    st.subheader("AI Review Analysis")

    st.info(
        "RoBERTa predictions will be available "
        "once model training is complete."
    )

    with st.expander("Product ingredients"):
        st.write(product["ingredients"])

# Methodology page
elif page == "Our Method":

    st.title("The Science Behind the Stars")

    st.subheader("Our Machine Learning Model")

    st.write(
        "Beyond the Stars uses RoBERTa-base, "
        "a pretrained transformer model, to predict "
        "numerical star ratings from written skincare reviews."
    )

    st.subheader("Model Inputs and Outputs")

    st.write("Input (X): Written customer review")
    st.write("Target (Y): Actual customer star rating")

    st.subheader("Model Evaluation")

    st.write(
        "We plan to evaluate predictive performance "
        "on unseen reviews and compare our model "
        "against simpler benchmarks."
    )

    st.subheader("Limitations")

    st.write(
        "Predicted ratings are not necessarily more "
        "accurate or truthful than customer ratings. "
        "Differences may reflect model error rather "
        "than inconsistencies in customer experiences."
    )

