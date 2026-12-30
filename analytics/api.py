from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
app = FastAPI()
class Payload(BaseModel):
    records: list[dict]
@app.post('/analyze')
def analyze(payload: Payload):
    if not payload.records or len(payload.records)>10000:
        raise HTTPException(400,'Provide 1 to 10000 records')
    df=pd.DataFrame(payload.records)
    required={'Date','Invoice_ID','Customer','Product','Quantity','Unit_Price','Payment_Status'}
    if not required.issubset(df.columns):
        raise HTTPException(400,f'Missing columns: {sorted(required-set(df.columns))}')
    try:
        df['Date']=pd.to_datetime(df['Date'],errors='raise')
        for col in ['Quantity','Unit_Price']:
            df[col]=pd.to_numeric(df[col],errors='raise')
        if df[['Quantity','Unit_Price']].isna().any().any() or (df[['Quantity','Unit_Price']]<0).any().any():
            raise ValueError('Invalid amounts')
        df['Payment_Status']=df['Payment_Status'].astype(str).str.strip().str.lower()
        if not df['Payment_Status'].isin(['paid','pending']).all():
            raise ValueError('Payment_Status must be Paid or Pending')
        if df[['Invoice_ID','Customer','Product']].isna().any().any():
            raise ValueError('Missing identifiers')
        # One invoice can have multiple product rows; invoice status must be consistent.
        if (df.groupby('Invoice_ID')['Payment_Status'].nunique()>1).any():
            raise ValueError('Conflicting statuses for an invoice')
        df['Amount']=(df['Quantity']*df['Unit_Price']).round(2)
        by_product=df.groupby('Product')['Amount'].sum().sort_values(ascending=False)
        by_customer=df.groupby('Customer')['Amount'].sum().sort_values(ascending=False)
        by_day=df.groupby(df['Date'].dt.strftime('%Y-%m-%d'))['Amount'].sum().sort_index()
        return {
            'total_sales':round(float(df['Amount'].sum()),2),
            'paid_amount':round(float(df.loc[df.Payment_Status=='paid','Amount'].sum()),2),
            'pending_amount':round(float(df.loc[df.Payment_Status=='pending','Amount'].sum()),2),
            'invoice_count':int(df.Invoice_ID.nunique()),
            'top_products':[{ 'name':str(k),'sales':round(float(v),2)} for k,v in by_product.head(5).items()],
            'top_customers':[{ 'name':str(k),'sales':round(float(v),2)} for k,v in by_customer.head(5).items()],
            'daily_sales':[{ 'date':str(k),'sales':round(float(v),2)} for k,v in by_day.items()],
            'note':'Amounts assume fully paid or fully pending invoices; no tax, returns, or partial payments.'
        }
    except (ValueError,TypeError,KeyError) as e:
        raise HTTPException(400,str(e))
