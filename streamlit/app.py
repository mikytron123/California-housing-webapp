import os

import httpx2
import polars as pl

import streamlit as st

API_PORT = os.getenv("API_PORT")
API_HOST = os.getenv("API_HOST", default="localhost")

if API_PORT is None:
    raise Exception("API_PORT must be set")


def main():
    df = pl.DataFrame()
    # headers
    st.title("California Housing Model")
    st.write("This app enables users to make predictions using a scikit learn model")
    # data upload
    st.subheader("1. Data upload")
    st.write("Upload a csv for predictions")
    uploaded_file = st.file_uploader("Choose a file")
    if uploaded_file is not None:
        df = pl.read_csv(uploaded_file)
        st.dataframe(
            df.head(),
            column_config={
                "_index": None,
            },
        )
    # prediction
    st.subheader("2. Predictions")
    if st.button("Get Predictions"):
        jsonreq = httpx2.post(
            f"http://{API_HOST}:{API_PORT}/predict",
            json={"input_data": df.to_dicts()},
        )
        preds = jsonreq.json()
        df = df.with_columns(pl.Series("Predictions", preds))
        st.dataframe(
            df,
            column_config={
                "_index": None,
            },
        )


if __name__ == "__main__":
    main()
