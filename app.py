import streamlit as st
import pandas as pd
from pathlib import Path
import ast
from PIL import Image, ImageOps

st.set_page_config(page_title='Beyond the Stars', page_icon='✨', layout='wide')
BASE = Path(__file__).resolve().parent
st.markdown('''<style>
.block-container {max-width:1400px;padding-top:3rem;}
.eyebrow {font-size:12px;letter-spacing:3px;color:#708B75;font-weight:600;}
.hero-title {font-family:Georgia,serif;font-size:clamp(32px,4vw,52px);line-height:1.15;color:#34483D;margin:20px 0;}
.hero-description {font-size:18px;line-height:1.7;color:#536458;}
.feature-card {background:#E7EDE3;padding:24px;border-radius:14px;min-height:230px;color:#34483D;}
.feature-card h3 {font-family:Georgia,serif;font-weight:400;color:#34483D;}
[data-testid="stImage"] img {border-radius:14px;}
.stButton button {border-radius:8px;}
</style>''', unsafe_allow_html=True)

@st.cache_data
def load_products():
    df = pd.read_csv(BASE / 'product_info.csv', dtype={'product_id':str})
    df = df[df['primary_category'] == 'Skincare'].copy()
    df['display_name'] = df['brand_name'].fillna('') + ' — ' + df['product_name'].fillna('')
    return df

@st.cache_data
def load_predictions():
    path = BASE / 'product_predictions.csv'
    if not path.exists():
        return pd.DataFrame(columns=['product_id','actual_avg','predicted_avg','n_reviews','mismatch_share','difference']).set_index('product_id')
    return pd.read_csv(path, dtype={'product_id': str}).set_index('product_id')

products = load_products()
predictions = load_predictions()
covered = products['product_id'].isin(predictions.index).sum()
categories = sorted(products['secondary_category'].dropna().unique().tolist())

def show_image(name):
    path = BASE / name
    if path.exists():
        st.image(str(path), use_container_width=True)
    else:
        st.caption(f'Image not yet uploaded: {name}')

def show_category_image(name):
    path = BASE / name
    if not path.exists() and name == 'cleansers.png':
        path = BASE / 'cleasnsers.png'
    if path.exists():
        with Image.open(path) as image:
            resized = ImageOps.fit(image.convert('RGB'), (600, 900), method=Image.Resampling.LANCZOS)
            st.image(resized, use_container_width=True)
    else:
        st.caption(f'Image not yet uploaded: {name}')

def explore(category='All categories'):
    st.session_state['navigation'] = 'Product Analysis'
    st.session_state['requested_category'] = category

st.sidebar.markdown('## beyond the stars.')
st.sidebar.caption('SKINCARE INTELLIGENCE')
page = st.sidebar.radio('Navigation', ['Home','Product Analysis','Our Method'], key='navigation', label_visibility='collapsed')
st.sidebar.divider()
st.sidebar.caption('Better insights. Better decisions.')

if page == 'Home':
    with st.container(border=True):
        left,right = st.columns([1,1],gap='large')
        with left:
            st.markdown('''<div class="eyebrow">A MORE INFORMED SKINCARE ROUTINE</div>
            <div class="hero-title">Your skin deserves more than a star rating.</div>
            <div class="hero-description">Discover the experiences behind customer ratings. Explore skincare products and make more informed purchasing decisions.</div>''',unsafe_allow_html=True)
            st.button('Explore skincare →',type='primary',on_click=explore)
        with right:
            show_image('hero.png')
    a,b,c = st.columns(3)
    a.metric('Skincare products',f'{len(products):,}')
    b.metric('Skincare brands',products['brand_name'].nunique())
    c.metric('Products with model predictions',f'{covered:,}')
    st.divider()
    st.header('Explore by category')
    featured = [('Moisturizers','moisturizers.png','Hydrate and nourish.'),('Cleansers','cleansers.png','Refresh and cleanse.'),('Treatments','treatments.png','Target your skin concerns.')]
    for col,(category,img,description) in zip(st.columns(3),featured):
        with col:
            show_category_image(img)
            label = category
            st.subheader(label)
            st.caption(description)
            target = next((x for x in categories if x.casefold() == category.casefold()),None)
            if target:
                st.button(f'Explore {label.lower()} →',on_click=explore,args=(target,),key=f'home_{category}')
    st.button('Browse all skincare categories →',on_click=explore)
    st.caption('Category images are digitally generated illustrations, not product photographs.')
    st.divider()
    st.header('Discover skincare differently.')
    for col,(n,title,desc) in zip(st.columns(3), [('01 / DISCOVER','Explore products','Browse skincare products across brands and categories.'),('02 / UNDERSTAND','Beyond the rating','Compare written customer experiences with numerical ratings where model results are available.'),('03 / DECIDE','Shop smarter','Use customer experiences to make more informed decisions.')]):
        with col:
            st.markdown(f'<div class="feature-card"><div class="eyebrow">{n}</div><h3>{title}</h3><p>{desc}</p></div>',unsafe_allow_html=True)
    st.divider()
    st.subheader('The intelligence behind your routine')
    st.write('Beyond the Stars uses machine learning and natural language processing to explore the relationship between written skincare reviews and star ratings.')
    st.caption('Academic prototype. Not affiliated with Sephora.')

elif page == 'Product Analysis':
    st.title('Explore Skincare')
    options = ['All categories'] + categories
    requested = st.session_state.pop('requested_category',None)
    if requested is not None:
        st.session_state['primary_filter'] = requested if requested in options else options[0]
    a,b,c = st.columns(3)
    category = a.selectbox('Skincare category',options,key='primary_filter')
    filtered = products if category == options[0] else products[products['secondary_category']==category]
    subs = ['All subcategories'] + sorted(filtered['tertiary_category'].dropna().unique().tolist())
    sub = b.selectbox('Subcategory',subs)
    if sub != subs[0]:
        filtered = filtered[filtered['tertiary_category']==sub]
    brands = ['All brands'] + sorted(filtered['brand_name'].dropna().unique().tolist())
    brand = c.selectbox('Brand',brands)
    if brand != brands[0]:
        filtered = filtered[filtered['brand_name']==brand]
    if st.checkbox('Only show products with model predictions'):
        filtered = filtered[filtered['product_id'].isin(predictions.index)]
    st.caption(f'{len(filtered):,} products available')
    if filtered.empty:
        st.warning('No products match these filters.')
    else:
        lookup = filtered.drop_duplicates('product_id').set_index('product_id')
        selected = st.selectbox('Search for a product',lookup.index.tolist(),format_func=lambda x:lookup.loc[x,'display_name'],index=None,placeholder='Choose or search for a skincare product...')
        if selected is not None:
            product = lookup.loc[selected]
            st.divider()
            st.caption(str(product['brand_name']))
            st.header(str(product['product_name']))
            st.caption(str(product['primary_category']))
            a,b,c = st.columns(3)
            for col,label,field,fmt in [(a,'Customer rating','rating','{:.1f} / 5'),(b,'Price','price_usd','${:.2f}'),(c,'Listed review count','reviews','{:,.0f}')]:
                value = product.get(field)
                col.metric(label,fmt.format(value) if pd.notna(value) else 'Not available')
            st.caption('Historical catalog data; prices and ratings may have changed.')
            for field,label in [('highlights','Product highlights'),('ingredients','Product ingredients')]:
                with st.expander(label):
                    value = product.get(field)
                    if pd.isna(value):
                        st.write('Not available.')
                    else:
                        try:
                            parsed = ast.literal_eval(str(value))
                            st.write(', '.join(map(str,parsed)) if isinstance(parsed,list) else str(value))
                        except (ValueError,SyntaxError):
                            st.write(str(value))
            st.divider()
            st.subheader('Review Rating Analysis')
            st.caption('Using machine learning to compare written reviews with customer star ratings.')
            if selected in predictions.index:
                result = predictions.loc[selected]
                actual = float(result['actual_avg'])
                predicted = float(result['predicted_avg'])
                gap = float(result['difference'])
                a,b,c = st.columns(3)
                a.metric('Actual review average', f'{actual:.2f} / 5')
                b.metric('Model-predicted average', f'{predicted:.2f} / 5')
                c.metric('Rating difference', f'{gap:+.2f}')
                st.caption(f"Based on {int(result['n_reviews']):,} analyzed reviews. Both averages refer to the analyzed review sample, not necessarily the full catalog rating.")
                st.write('Actual customer rating')
                st.progress(min(1.0,max(0.0,actual/5)))
                st.write('Rating predicted from written reviews')
                st.progress(min(1.0,max(0.0,predicted/5)))
                if abs(gap) < 0.10:
                    st.write('The model-predicted average is very close to the actual customer rating.')
                elif gap < 0:
                    st.write('The model predicts a lower average rating from the written reviews than customers actually assigned.')
                elif gap > 0:
                    st.write('The model predicts a higher average rating from the written reviews than customers actually assigned.')
                else:
                    st.write('The actual and predicted averages are aligned at the reported precision.')
                if result['n_reviews'] < 30:
                    st.caption('Small review sample: interpret this comparison with extra caution.')
                st.caption('A rating gap can reflect model error or systematic prediction bias. It does not prove that the listed rating is misleading or that the product is effective.')
            else:
                st.info('Model predictions are not available for this product.')

else:
    st.title('The Science Behind the Stars')
    st.write('Traditional ratings summarize customer experiences but may not capture everything in written reviews.')
    st.divider()
    st.subheader('01 / Our Dataset')
    a,b,c = st.columns(3)
    a.metric('Skincare products',f'{len(products):,}')
    b.metric('Skincare brands',products['brand_name'].nunique())
    c.metric('Rating scale','1–5 stars')
    st.write('We filter the Sephora product catalog to skincare. The associated review dataset provides written reviews and star ratings. The catalog size is not the model training sample size.')
    st.markdown('[Original Kaggle dataset](https://www.kaggle.com/datasets/nadyinky/sephora-products-and-skincare-reviews)')
    st.divider()
    st.subheader('02 / Machine Learning Model')
    st.write('Our DistilRoBERTa model predicts customer star ratings from written review text using supervised learning.')
    a,b = st.columns(2)
    a.markdown('**Input (X)** — Written customer review')
    b.markdown('**Target (Y)** — Actual star rating (1–5)')
    st.write('Unit of observation: one customer review.')
    st.divider()
    st.subheader('03 / Model Evaluation')
    st.write('Evaluate on held-out reviews against a baseline. For classification, report accuracy and macro-F1; MAE can also capture the size of rating errors.')
    st.write(f'Product-level predictions are available for {covered:,} products in the skincare catalog. We compare actual and predicted averages from the analyzed reviews for each product.')
    st.caption('These aggregated predictions are not a held-out evaluation metric. The exported file does not identify training or test membership.')
    st.divider()
    st.subheader('04 / Limitations and Future Expansion')
    st.markdown('- Reviews are subjective and may not represent every shopper.\n- Rating differences can reflect model error.\n- Historical prices and formulations may change.\n- The model has not been validated on other beauty categories.\n- Predictions do not establish individual product effectiveness.')
    st.caption('Beyond the Stars | SI 465 Final Project | University of Michigan')



