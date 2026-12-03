
import streamlit as st
import pandas as pd
from pathlib import Path

# -----------------------------------------
# PAGE CONFIGURATION
# -----------------------------------------

st.set_page_config(
    page_title="Beyond the Stars",
    page_icon="✨",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent

# -----------------------------------------
# CUSTOM WEBSITE STYLING
# -----------------------------------------

st.markdown("""
<style>

.block-container {
    padding-top: 3rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

.eyebrow {
    font-size: 12px;
    letter-spacing: 3px;
    color: #708B75;
    font-weight: 600;
    margin-bottom: 15px;
}

.hero-title {
    font-family: Georgia, serif;
    font-size: clamp(32px, 4vw, 52px);
    line-height: 1.15;
    font-weight: 400;
    color: #34483D;
    margin: 20px 0;
}

.hero-description {
    font-size: 18px;
    line-height: 1.7;
    color: #536458;
    margin-bottom: 20px;
}

.feature-card {
    background-color: #E7EDE3;
    padding: 25px;
    border-radius: 14px;
    min-height: 210px;
}

.feature-card h3 {
    font-family: Georgia, serif;
    color: #34483D;
    font-weight: 400;
}

.section-title {
    font-family: Georgia, serif;
    font-size: 32px;
    color: #34483D;
    margin-top: 15px;
    margin-bottom: 15px;
}

[data-testid="stImage"] img {
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #34483D;
}

.stButton button {
    border-radius: 8px;
    font-weight: 500;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------------
# LOAD PRODUCT DATA
# -----------------------------------------

@st.cache_data
def load_products():
    df = pd.read_csv(BASE_DIR / "product_info.csv")

    # Keep only skincare products
    df = df[
        df["primary_category"] == "Skincare"
    ].copy()

    df["display_name"] = (
        df["brand_name"].fillna("") + " — " +
        df["product_name"].fillna("")
    )

    return df

products = load_products()

# Display images if available
def show_image(filename):
    image_path = BASE_DIR / filename

    if image_path.exists():
        st.image(str(image_path), use_container_width=True)
    else:
        st.caption(f"Image not yet uploaded: {filename}")

# -----------------------------------------
# NAVIGATION
# -----------------------------------------

st.sidebar.markdown("## beyond the stars.")
st.sidebar.caption("SKINCARE INTELLIGENCE")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Product Analysis", "Our Method"],
    key="navigation",
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.caption(
    "Better insights. Better decisions."
)

def explore_products(category="All categories"):
    st.session_state["navigation"] = "Product Analysis"
    st.session_state["category_filter"] = category

# -----------------------------------------
# HOMEPAGE
# -----------------------------------------

if page == "Home":

    # Main homepage hero
    with st.container(border=True):

        left, right = st.columns([1.2, 1], gap="large")

        with left:

            st.markdown("""
            <div class="eyebrow">
                A MORE INFORMED SKINCARE ROUTINE
            </div>

            <div class="hero-title">
                Your skin deserves more
                than a star rating.
            </div>

            <div class="hero-description">
                Discover what real customers are saying,
                beyond the numbers. Explore skincare
                through AI-powered review analysis and
                make more informed decisions about
                your routine.
            </div>
            """, unsafe_allow_html=True)

            st.button(
                "Explore skincare →",
                type="primary",
                on_click=explore_products
            )

        with right:
            show_image("hero.png")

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

    # Explore by category
    st.markdown("""
    <div class="section-title">
        Explore by category
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "Discover products for every step of your routine."
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:

        show_image("moisturizers.png")

        st.markdown("### Moisturizers")
        st.caption("Hydrate and nourish.")

        st.button(
            "Explore moisturizers →",
            on_click=explore_products,
            args=("Moisturizers",),
            key="moisturizer_button"
        )

    with col2:

        show_image("cleansers.png")

        st.markdown("### Cleansers")
        st.caption("Refresh and cleanse.")

        st.button(
            "Explore cleansers →",
            on_click=explore_products,
            args=("Cleansers",),
            key="cleanser_button"
        )

    with col3:

        show_image("treatments.png")

        st.markdown("### Treatments")
        st.caption("Target your skin concerns.")

        st.button(
            "Explore treatments →",
            on_click=explore_products,
            args=("Treatments",),
            key="treatment_button"
        )

    st.caption(
        "AI-generated category imagery for illustration."
    )

    st.divider()

    # Explain the product
    st.markdown("""
    <div class="section-title">
        Discover skincare differently.
    </div>
    """, unsafe_allow_html=True)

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
            <p>Explore how written customer experiences
            compare with numerical star ratings.</p>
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

    st.markdown(
        "### The intelligence behind your routine"
    )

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

# -----------------------------------------
# PRODUCT ANALYSIS PAGE
# -----------------------------------------

elif page == "Product Analysis":

    st.markdown("""
    <div class="eyebrow">
        DISCOVER YOUR NEXT SKINCARE FAVORITE
    </div>
    """, unsafe_allow_html=True)

    st.title("Explore Skincare")

    st.write(
        "Explore skincare products, discover their "
        "ingredients, and go beyond traditional "
        "customer ratings."
    )

    # Category and brand filters
    col1, col2 = st.columns(2)

    categories = ["All categories"] + sorted(
        products["secondary_category"].dropna().unique().tolist()
    )

    if (
        st.session_state.get("category_filter")
        not in categories
    ):
        st.session_state["category_filter"] = "All categories"

    with col1:

        category = st.selectbox(
            "Skincare category",
            categories,
            key="category_filter"
        )

    filtered = products.copy()

    if category != "All categories":
        filtered = filtered[
            filtered["secondary_category"] == category
        ]

    brands = ["All brands"] + sorted(
        filtered["brand_name"].dropna().unique().tolist()
    )

    with col2:

        brand = st.selectbox(
            "Brand",
            brands
        )

    if brand != "All brands":
        filtered = filtered[
            filtered["brand_name"] == brand
        ]

    st.caption(
        f"{len(filtered):,} products available"
    )

    # Product search
    if filtered.empty:

        st.warning(
            "No products match your selected filters."
        )

    else:

        selected = st.selectbox(
            "Search for a product",
            sorted(filtered["display_name"].unique()),
            index=None,
            placeholder="Choose or search for a skincare product..."
        )

        if selected is None:

            st.info(
                "Select a product to explore its details."
            )

        else:

            product = filtered[
                filtered["display_name"] == selected
            ].iloc[0]

            st.divider()

            st.caption(product["brand_name"])

            st.header(product["product_name"])

            if pd.notna(product["secondary_category"]):
                st.caption(product["secondary_category"])

            # Product metrics
            col1, col2, col3 = st.columns(3)

            with col1:

                rating = product["rating"]

                st.metric(
                    "Customer rating",
                    f"{rating:.1f} / 5"
                    if pd.notna(rating)
                    else "Not available"
                )

            with col2:

                price = product["price_usd"]

                st.metric(
                    "Price",
                    f"${price:.2f}"
                    if pd.notna(price)
                    else "Not available"
                )

            with col3:

                reviews = product["reviews"]

                st.metric(
                    "Listed review count",
                    f"{reviews:,.0f}"
                    if pd.notna(reviews)
                    else "Not available"
                )

            st.caption(
                "Product information comes from the "
                "historical Sephora dataset. Prices "
                "and ratings may have changed."
            )

            st.divider()

            # Product information
            st.subheader("Get to know your product")

            with st.expander("Product highlights"):

                highlights = product.get("highlights")

                if pd.notna(highlights):
                    st.write(highlights)
                else:
                    st.write(
                        "No product highlights available."
                    )

            with st.expander("Product ingredients"):

                ingredients = product.get("ingredients")

                if pd.notna(ingredients):
                    st.write(ingredients)
                else:
                    st.write(
                        "No ingredient information available."
                    )

            st.divider()

            # Future machine learning results
            st.markdown("""
            <div class="eyebrow">
                THE INTELLIGENCE BEHIND THE STARS
            </div>
            """, unsafe_allow_html=True)

            st.subheader("AI Review Analysis")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Actual review average", "—")

            with col2:
                st.metric("AI-predicted average", "—")

            with col3:
                st.metric("Rating difference", "—")

            st.info(
                "RoBERTa predictions will be available "
                "once model training and evaluation "
                "are complete."
            )

            st.write(
                "Our model is designed to predict star "
                "ratings from written customer reviews. "
                "Comparing these predictions with actual "
                "ratings may reveal differences between "
                "the language of reviews and their "
                "numerical scores."
            )

            st.caption(
                "Predicted ratings are not necessarily "
                "more accurate than customer ratings."
            )

# -----------------------------------------
# METHODOLOGY PAGE
# -----------------------------------------

elif page == "Our Method":

    st.markdown("""
    <div class="eyebrow">
        TRANSPARENCY IN EVERY INSIGHT
    </div>
    """, unsafe_allow_html=True)

    st.title("The Science Behind the Stars")

    st.write(
        "Traditional star ratings provide a convenient "
        "summary of customer experiences, but they may "
        "not fully capture the information contained "
        "in written reviews."
    )

    st.divider()

    st.subheader("01 / Our Dataset")

    col1, col2 = st.columns(2)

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

    st.write(
        "Our project uses the Sephora Products and "
        "Skincare Reviews dataset, which contains "
        "product information and approximately "
        "one million skincare customer reviews."
    )

    st.markdown(
        "[View the original dataset on Kaggle]"
        "(https://www.kaggle.com/datasets/"
        "nadyinky/sephora-products-and-skincare-reviews)"
    )

    st.divider()

    st.subheader("02 / Our Machine Learning Model")

    st.write(
        "Our proposed model uses RoBERTa-base, "
        "a pretrained transformer model that can "
        "learn contextual relationships within text."
    )

    st.write(
        "We frame the problem as supervised "
        "multiclass classification, where the model "
        "learns to predict a customer's star rating "
        "from their written review."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("**Model input (X)**")

        st.write(
            "Written customer review text."
        )

    with col2:

        st.markdown("**Target variable (Y)**")

        st.write(
            "Actual customer star rating, "
            "ranging from 1 to 5."
        )

    st.markdown("**Unit of observation**")

    st.write(
        "An individual customer review."
    )

    st.divider()

    st.subheader("03 / Model Evaluation")

    st.write(
        "We plan to evaluate the model on unseen "
        "customer reviews and compare its performance "
        "against simpler baseline models."
    )

    st.write(
        "Because customer ratings may be imbalanced, "
        "accuracy alone may not fully reflect "
        "predictive performance. Macro-F1 can help "
        "evaluate performance across rating classes."
    )

    st.info(
        "Final model performance and benchmark "
        "results will be added after evaluation."
    )

    st.divider()

    st.subheader("04 / Limitations")

    st.markdown("""
    - Customer reviews are subjective and may not
      represent every shopper's experience.
    - Predicted ratings are not necessarily more
      accurate than actual customer ratings.
    - Differences between actual and predicted ratings
      may reflect model error.
    - Historical product information may not reflect
      current prices, formulations, or availability.
    - The model does not establish whether a skincare
      product will be effective for a particular person.
    """)

    st.divider()

    st.caption(
        "Beyond the Stars | SI 465 Final Project | "
        "University of Michigan"
    )

    st.caption(
        "This website is an academic prototype and "
        "does not provide medical or dermatological advice."
    )


