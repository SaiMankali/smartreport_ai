import os
import pandas as pd
import requests
import streamlit as st
import hmac

def check_password():
    if st.session_state.get("authenticated", False):
        return True

    password = st.text_input(
        "Enter Demo Password",
        type="password"
    )

    if st.button("Login"):
        expected = os.environ.get("DEMO_PASSWORD", "")

        if expected and hmac.compare_digest(
            password,
            expected
        ):
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Incorrect password")

    return False
st.set_page_config(page_title='SmartReport AI',page_icon='📊',layout='wide')
if not check_password():
    st.stop()
st.title('📊 SmartReport AI')
st.caption('Distributor sales reporting with n8n + local LLM | Prototype with fictional data')
upload=st.file_uploader('Upload sales Excel (.xlsx) or CSV',type=['xlsx','csv'])
if upload:
    try:
        df=pd.read_csv(upload) if upload.name.lower().endswith('.csv') else pd.read_excel(upload)
        st.dataframe(df.head(20),use_container_width=True)
        if st.button('Generate AI Business Report',type='primary'):
            records=df.where(pd.notnull(df),None).copy()
            if 'Date' in records:
                records['Date']=pd.to_datetime(records['Date']).dt.strftime('%Y-%m-%d')
            with st.spinner('Calculating KPIs and asking local AI...'):
                response=requests.post(os.environ['N8N_URL'],json={'records':records.to_dict('records')},timeout=300)
                response.raise_for_status()
                result=response.json()
            if isinstance(result,list): result=result[0]
            metrics=result.get('metrics',{})
            if not metrics: st.error(str(result));st.stop()
            a,b,c,d=st.columns(4)
            a.metric('Sales',f"₹{metrics['total_sales']:,.2f}")
            b.metric('Pending',f"₹{metrics['pending_amount']:,.2f}")
            c.metric('Paid',f"₹{metrics['paid_amount']:,.2f}")
            d.metric('Invoices',metrics['invoice_count'])
            st.subheader('Daily Sales')
            st.bar_chart(pd.DataFrame(metrics['daily_sales']).set_index('date')['sales'])
            st.subheader('Top Products')
            st.dataframe(pd.DataFrame(metrics['top_products']),hide_index=True)
            st.subheader('AI Business Insights')
            st.write(result.get('ai_insights','No AI output received'))
            st.info(metrics.get('note',''))
            st.download_button('Download summary (text)',data=str(result.get('ai_insights','')),file_name='smartreport_insights.txt')
    except Exception as e:
        st.error(f'Report failed: {e}. Check n8n execution logs and Ollama model.')
