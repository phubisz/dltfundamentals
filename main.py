import dlt
import requests
import pandas

def get_data():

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


def main():

    pipeline = dlt.pipeline(
    pipeline_name="customers_pipeline",
    destination="duckdb",
    dataset_name="raw_data",
    dev_mode=True,
)
    pipeline.dataset().customers.df()


if __name__ == "__main__":
    main()
