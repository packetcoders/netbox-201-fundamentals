# Workbook 3: Assurance

## Learning Objectives

By the end of this workbook, you will be able to:
- Navigate the Assurance interface and understand deviation types.
- Review ingested data and the changes required to apply deviations.
- Select and apply deviations to a target branch.
- Complete the Change Management workflow for discovered data.
- Validate imported data by reviewing tenant associations.

## Overview

In the previous workbook, you imported data into NetBox using the Diode SDK and Discovery Agents. Because Assurance is enabled, all ingested data has been held for review rather than being applied directly. The imported data is:

- Held for review via the Assurance feature
- Associated with a default branch
- Tagged with a Tenant related to the import method:
  - **Diode SDK - Import from Excel**
  - **Diode SDK - Simple Device Creation**
  - **Network Discovery Agent**
  - **Device Discovery Agent**

In this workbook, you will review the deviations, apply them to a branch, complete the change management approval process, and validate the final imported data.

## Before You Begin

The following prerequisites are required before beginning these exercises:

1. Completion of **Workbook 2: Discovery** (data has been imported via Diode SDK and Discovery Agents).
2. Access to a NetBox instance with Assurance enabled.
3. A Change Management policy configured (from Workbook 1).

> [!NOTE]
> Your username and password would have been supplied to you previously.

---

## Exercise 1: Review Deviations

In this exercise, you will explore the Assurance interface and understand how deviations represent the differences between discovered data and the current NetBox state.

### Task 1 – Explore Deviation Types

1. Navigate to **Assurance** in the NetBox menu.
2. Locate and click on **Deviation Types** to see the different categories of deviations.
3. Review the available deviation types and their descriptions.

### Task 2 – Review All Deviations

1. Navigate to **Assurance > All Deviations**.
2. Observe the list of deviations that have been captured from your imports in Workbook 2.
3. Click on one of the deviations to open its detail view.
4. Review the information displayed:

   | Section | Description |
   |---------|-------------|
   | Ingested Data | The data that was discovered or imported |
   | Required Changes | The operations needed to apply this deviation |

5. Click on the **Changes** tab to see detailed information about:
   - The various operations involved (create, update, delete)
   - The specific data that will be modified

> [!TIP]
> Understanding deviation details helps you make informed decisions about which data to accept and which to reject.

---

## Exercise 2: Apply Deviations to a Branch

In this exercise, you will create a branch for the discovered data and apply the deviations to that branch.

### Task 1 – Create a Branch for Discovered Data

1. Navigate to **Branching > Branches**.
2. Click **+ Add** to create a new branch.
3. Fill in the branch details:

   | Setting | Description |
   |---------|-------------|
   | Name    | Enter **discovered-data** |

4. Click **Create** to save the branch.

### Task 2 – Select and Apply Deviations

1. Navigate to **Assurance > All Deviations**.
2. At the bottom right of the page, change the pagination to **500 per Page** to view all deviations.
3. Select the **top entry** by clicking its radio button or checkbox.
4. Hold **Shift** and click the **bottom entry** to select all deviations in between.
5. Click **Apply Selected** (or the equivalent bulk action button).
6. In the dialog that appears, select the branch **discovered-data**.
7. Click **Apply Deviations** to commit the changes to the branch.

> [!NOTE]
> Applying deviations to a branch stages the changes but does not merge them into main. The changes must still go through the merge and approval process.

---

## Exercise 3: Merge Changes to Main

In this exercise, you will merge the discovered data from the feature branch into the main branch, following the Change Management approval workflow.

### Task 1 – Review Changes Ahead

1. Navigate to **Branching > Branches** and select **discovered-data**.
2. Click on **Changes Ahead** to see all the changes staged in this branch.
3. Review the list of objects that will be merged into main.

### Task 2 – Attempt to Merge

1. Click the **Merge** button.
2. Observe the message that appears.

**Question**: What message did you receive?

<details>
<summary><b>Answer</b></summary>
<br>
You should receive a message indicating that you cannot merge because no change request has been approved. The Change Management policy is enforcing the approval requirement.

</details>

### Task 3 – Submit for Review

1. Click **Change Request** or **Request Review**.
2. Click **Select Request Review**.
3. Select your Change Management **Policy** from the dropdown.
4. Set the status to **Needs Review**.
5. Observe the status indicators:
   - The policy rules should show a **cross** (incomplete)
   - The status should show **Needs Review**

### Task 4 – Review the Changes

1. Navigate to the **Changes** tab within the change request.
2. Review each change that will be applied.
3. Optionally, add comments on specific changes if you have feedback or notes.

### Task 5 – Approve the Changes

1. Click **Add Review**.
2. In the review dialog, set the status to **Approved**.
3. Submit the review.
4. Observe the updated status:
   - The status should now show **Approved**
   - The policy rules should show **complete** (checkmark)

### Task 6 – Complete the Merge

1. Click **Merge** to merge the approved changes.
2. Confirm the merge operation when prompted.
3. Wait for the merge to complete successfully.

> [!TIP]
> After a successful merge, you can delete the feature branch if it is no longer needed.

---

## Exercise 4: Validate Imported Data

In this exercise, you will verify that all imported data is now present in the main branch and properly organized by tenant.

### Task 1 – Switch to Main Branch

1. Use the branch selector to switch to the **main** branch.
2. Confirm that you are now viewing the main branch.

### Task 2 – Review Tenants and Related Objects

1. Navigate to **Organization > Tenants**.
2. Observe the list of tenants. You should see tenants created for each import type:
   - Diode SDK - Import from Excel
   - Diode SDK - Simple Device Creation
   - Network Discovery Agent
   - Device Discovery Agent

3. Click on each tenant to open its detail view.
4. On the right side of the page, locate the **Related Objects** section.
5. Review the objects assigned to each tenant.

**Question**: What do you observe about the related objects for each tenant?

<details>
<summary><b>Answer</b></summary>
<br>
Each tenant shows the objects that were imported using that specific method. For example, the "Diode SDK - Simple Device Creation" tenant should show the leaf-01, leaf-02, and leaf-03 devices you created in Workbook 2. This organization helps track the source of imported data.

</details>

---

## Summary

Congratulations! You have successfully completed the Assurance workflow. In this workbook, you have:

- Reviewed deviations and understood the difference between ingested data and required changes
- Created a dedicated branch for discovered data
- Applied deviations in bulk to the feature branch
- Completed the Change Management approval process
- Merged discovered data into the main branch
- Validated the imported data by reviewing tenant associations

You now understand how NetBox's Assurance feature provides governance over discovered and imported data, ensuring that all changes are reviewed and approved before affecting production.
