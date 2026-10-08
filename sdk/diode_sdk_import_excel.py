from netboxlabs.diode.sdk import DiodeClient
from netboxlabs.diode.sdk.ingester import Device, Entity
from dotenv import load_dotenv
import pandas as pd
import os

load_dotenv(".env")

TENANT = "Diode SDK - Import from Excel"


def main():
    with DiodeClient(
        app_name="diode-sdk-excel",
        app_version="0.1.0",
        target=os.getenv("DIODE_TARGET"),
        client_id=os.getenv("DIODE_CLIENT_ID"),
        client_secret=os.getenv("DIODE_CLIENT_SECRET"),
    ) as client:

        entities = []

        df = pd.read_excel("devices.xlsx")

        print("Adding devices:")
        for row in df.itertuples():
            print("  -- Device:", row.device_name)
            device = Device(
                name=row.device_name,
                device_type=row.device_type,
                site=row.site,
                role=row.role,
                manufacturer=row.manufacturer,
                tenant=TENANT
            )

            entities.append(Entity(device=device))

        print("Ingesting devices...")
        response = client.ingest(entities=entities)

        if response.errors:
            print("Errors:")
            for error in response.errors:
                print(error)
        else:
            print("Devices ingested successfully")


if __name__ == "__main__":
    main()
