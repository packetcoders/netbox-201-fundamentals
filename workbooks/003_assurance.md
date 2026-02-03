# Workbook 3: Assurance

## Learning Objectives

By the end of this workbook, you will be able to:
- 


## Overview

In the previous workbook, you imported data into NetBox using the Diode SDK and Discovery Agents. Because Assurance is enabled, all ingested data has been held for review rather than being applied directly. The imported data is:

- Held for review via the Assurance feature
- Tagged with a Tenant related to the import method:
  - **Diode SDK - Import from Excel**
  - **Diode SDK - Simple Device Creation**
  - **Network Discovery Agent**
  - **Device Discovery Agent**

In this workbook, you will review the deviations, apply them to a branch, complete the change management approval process, and validate the final imported data.

## Before You Begin

- Please ensure you can access your NetBox instance using the URL and credentials provided to you.
- Please ensure you have completed **Workbook 2: Discovery**. This is to ensure data has been ingested into NetBox Diode, and is ready for review within NetBox assurance.

## Exercise 1: Reviewing Deviations

In this exercise, you will explore the Assurance interface and understand how deviations represent the differences between discovered data and the current NetBox state.

### Task 1 – Explore Deviation Types

1. Navigate to **Assurance > *Deviation Types** in the NetBox menu.
2. Within the UI you will see:
  - a table with the deviation types, based on your previous imports from Workbook 2.
  - Also you will see the count of deviations per type and also objects affected.

### Task 2 – Review All Deviations

1. Navigate to **Assurance > All Deviations**.
2. Observe the list of all deviations from your previous imports.
3. Click on one of the deviations to open its detail view.
4. Review the information displayed:

   | Section | Description |
   |---------|-------------|
   | Ingested Data | The data that was discovered, imported |
   | Changes | The objects that will be created, updated, or deleted to apply this deviation |

5. Click on one of the objects within the **Changes** table. You will now see detailed information about the object operations required to apply the deviation.

> [!TIP]
> Understanding deviation details helps you make informed decisions about which data to accept and which to reject.



## Exercise 2: Apply Deviations to a Branch

In this exercise, you will create a branch for the discovered data and apply the deviations to that branch.

### Task 1 – Create a Branch for Discovered Data

1. Navigate to **Branching > Branches**.
2. Click **+ Add** to create a new branch.
3. Fill in the branch details:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **nb_assurance_applied_deviations** |

4. Click **Create** to save the branch.

### Task 2 – Ignore Deviations

1. Navigate to **Assurance > All Deviations**.
2. At the bottom right of the page, change the pagination to **500 per Page** to view all deviations.
3. Select all the devations with a source of **diode-sdk-excel**.

> [!TIP]
> To select multiple deviations, hold **Shift** and click the **bottom entry** to select all deviations in between.

4. Once selected click **Ignore Selected**.
5. Navigate to **Assurance > Archived Deviations**.
6. Observe the list of ignored deviations from your previous steps.

### Task 3 – Apply Deviations to a Branch

1. Navigate to **Assurance > All Deviations**.
2. At the bottom right of the page, change the pagination to **500 per Page** to view all deviations. 
3. Select all the devations within the list.
4. Once selected click **Apply Selected**.
5. Select the branch **nb_assurance_applied_deviations**.
6. Click **Apply Deviations** to commit the changes to the branch.

## Exercise 3: Merge Changes to Main

In this exercise, you will merge the applied deviations from our branch ****nb_assurance_applied_deviations** into the **main** branch, whilst also following the Change Management approval process.

### Task 1 – Review Changes Ahead

1. Navigate to **Branching > Branches** and select **nb_assurance_applied_deviations**.
2. Click on **Changes Ahead** to see all the changes staged in this branch.
3. Review the list of objects that will be merged into **main**.

### Task 2 – Attempt to Merge

1. Click the **Merge** button.
2. Observe the message that appears.

**Question**: What message did you receive?

<details>
<summary><b>Answer</b></summary>
<br>
You should receive a message saying:

> No change request has been approved for this branch. Only dry runs are permitted

In other words you cannot merge because no change request has been approved. The Change Management policy is enforcing the approval requirement.

</details>

### Task 3 – Raise a Change Request

1. Click **Request Review**.
2. Create a new change request with the following details:

| Field | Setting |
|---------|-------------|
| Name    | Enter **Imported Data** |
| Policy  | Select **Standard Review Policy** |
| Branch  | Select **nb_assurance_applied_deviations** |
| Status  | Select **Needs Review** |
| Priority | Select **Normal** |



### Task 4 – Approve Change Request

1. Go to **Branching > Branches** and select **nb_assurance_applied_deviations**.
2. Click **Change Request**.
3. Click on the **Add Review** button (right hand side)
3. Select **Approved** as the **Status**. 
4. Click **Create**.

You will now see the status of the **Change Request** has changed to **Approved**.

### Task 5 – Merge the Changes

1. With the change request now approved, click **Merge**
2. Enable **Commit Changes**.
3. Click **Merge Branch**.

Your imports via NetBox Discovery have now been:
- Imports via NetBox Discovery have been reviewed in NetBox Assurance
- Changes were isolated in a dedicated branch
- Updates were approved through NetBox Change Management


## Exercise 4: Validate Imported Data

In this exercise, you will verify that the selected imported data is now present in the main branch and properly organized by tenant.

### Task 1 – Switch to Main Branch

1. Use the branch selector to switch to the **main** branch.
2. Confirm that you are now viewing the main branch.

### Task 2 – Review Tenants and Related Objects

1. Navigate to **Organization > Tenants**.
2. Observe the list of tenants. You should see tenants created for each import type:
   - Diode SDK - Simple Device Creation
   - Network Discovery Agent
   - Device Discovery Agent

3. Click on each tenant to open its detail view.
4. On the right side of the page, locate the **Related Objects** section.
5. Review the objects assigned to each tenant.

**Question**: Why do we not see the tenant: Diode SDK - Import from Excel?

<details>
<summary><b>Answer</b></summary>
<br>
This tenant was not created as we ignored the deviations from this import. Resulting in the discovery objects not being added to the branch: nb_assurance_applied_deviations.

</details>

## Congratulations! 

You have successfully:
✅ Isolated changes using NetBox branching
✅ Enforced review policies with Change Management before merge
✅ Ingested data from multiple sources via NetBox Discovery and its Diode SDK and Discovery Agents
✅ Used NetBox Assurance to review deviations and selectively apply approved changes


