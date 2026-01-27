Workbook 2

Exercise 1 - Working with Diode SDK
within this Exercise we will import data into NetBox using the various NetBox Discovery options.

Task - Create and Assign Discovery Brnach
Go to branches and create a branch called imported_via_diode
Go to Diode plugin and set the branch to imported_via_diode


Task 1 - Create Devices within NetBox
Review the diode_sdk_import_create .py script.
Update the script to create another 2 devices.

Solution

    device_1 = Device(
        name="leaf-01",
        device_type="vEOS",
        site="lab",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )
    device_2 = Device(
        name="leaf-02",
        device_type="vEOS",
        site="lab",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )
    device_3 = Device(
        name="leaf-03",
        device_type="vEOS",
        site="lab",
        role="leaf",
        manufacturer="Arista",
        tenant=TENANT
    )

Go to NetBox and answer the following
Has the imported adata been added to the main branch? No
Is the iumport data showing within the imported_via_diode branch. No
Where are the changes? And why are no changes shown in main or imported_via_diode branch? Because they are held within
A. because the data is held within the Assusrance section of NetBox to be approved and applied.
What would happen if Assurance was not enabled?
A. The changes would be placed into the branch set within the Diode plugin under its settings. and show as changes ahead




Task 2 - Importing Excel
Review the diode_sdk_import_excel.pu script.
Update the script to ensure all devices are imported with a site of Chicago. will need to update site=row.site, to site="Chicago",
If you wanted to change the name of the excel spreadsheet being imported what would you need to change?
Run the script using the command:

witin Workbnook 3 we will move into Assuarnce and work with the ingested data.








Exercise 2 - Working with Discovery Agents

Task 1 work with network discover

Task 2
We will now import data into Netbox using device discovery.

Review the network agent.yaml
Add another device to the scope dso that we import in 172.29.154.102
once added run the command via the terminal.
You should get a success message.
If you are to go into NetBox you will not yet see the imported devices.


witin  WB 3 we will move into Assuarnce and work with the ingested data.



