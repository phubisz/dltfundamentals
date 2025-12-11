import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import dlt
    import requests

    @dlt.resource(name="customers")
    def fetch_customers():
        response = requests.get("https://jaffle-shop.dlthub.com/api/v1/customers?limit=100")
        yield response.json()

    pipeline = dlt.pipeline(
        pipeline_name="customers_pipeline",
        destination="duckdb",
        dataset_name="raw_data",
        dev_mode=True,
    )
    load_info = pipeline.run(fetch_customers())
    print(load_info)
    return (pipeline,)


@app.cell
def _(pipeline):
    # NOTE: This line displays the data of the customers table in a marimo table
    pipeline.dataset().customers.df()
    return


@app.cell
def _(pipeline):
    # NOTE: This line allows your data to be explored in the marimo datasources which is the third item from the top in the left sidebar
    con = pipeline.dataset().ibis()
    return


if __name__ == "__main__":
    app.run()
