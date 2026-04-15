## 1. Create the Site

- Navigate to: **DCIM → Sites**
- Click **Add**
- Enter:
  - Name: `lab`
  - Slug: `lab`
- Click **Create**

## 2. Create the Location

- Navigate to: **DCIM → Locations**
- Click **Add**
- Enter:
  - Name: `Chicago`
  - Slug: `chicago`
  - Site: `lab`
- Click **Create**



## 3. Create the Manufacturer

- Navigate to: **DCIM → Manufacturers**
- Click **Add**
- Enter:
  - Name: `Arista`
  - Slug: `arista`
- Click **Create**



## 4. Create the Device Type

- Navigate to: **DCIM → Device Types**
- Click **Add**
- Enter:
  - Manufacturer: `Arista`
  - Model: `vEOS`
  - Slug: `veos`
- Click **Create**



## 5. Create the Device Role

- Navigate to: **DCIM → Device Roles**
- Click **Add**
- Enter:
  - Name: `Leaf`
  - Slug: `leaf`
- Click **Create**



## 6. Create the Device

- Navigate to: **DCIM → Devices**
- Click **Add**
- Enter:
  - Name: `leaf2`
  - Device Type: `vEOS`
  - Device Role: `Leaf`
  - Site: `lab`
  - Location: `Chicago`
  - Status: `Active`
- Click **Create**