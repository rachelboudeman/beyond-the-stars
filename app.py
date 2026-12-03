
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
page = st.sidebar.radio(
    "Explore",
    ["Home", "Product Analysis", "Our Method"]
)

# Homepage
if page == "Home":

    st.caption("SMARTER SKINCARE STARTS HERE")

    st.title("Beyond the Stars")

    st.header("Good skin starts with better insights.")

    st.write(
        "Discover the experiences behind the stars "
        "with AI-powered skincare review analysis."
    )

    st.divider()

    st.subheader("Go beyond the average rating.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Products in catalog", f"{len(products):,}")

    with col2:
        st.metric("Brands", products["brand_name"].nunique())

    with col3:
        st.metric("Rating scale", "1–5 stars")

    st.divider()

    st.subheader("Discover. Understand. Decide.")

    st.write(
        "Traditional star ratings do not always capture "
        "the full customer experience. Beyond the Stars "
        "uses natural language processing to explore "
        "the relationship between written reviews "
        "and numerical ratings."
    )

    st.info(
        "Visit Product Analysis in the sidebar "
        "to explore skincare products."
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

