# Medical Facilities Data Schema

This document describes the structure of the medical facilities dataset extracted from `健保特約醫療院所名冊.csv`.

| Column Name (Traditional Chinese) | Description | Example | SQL Column Name (Proposed) |
| :--- | :--- | :--- | :--- |
| 分區業務組別代碼 | NHI Branch Code | 1 | branch_code |
| 醫事機構代碼 | Medical Facility ID | 0101090517 | facility_id |
| 權屬別名稱 | Ownership Category | 部立及直轄市立醫院 | ownership_type |
| 醫事機構名稱 | Name of Medical Facility | 臺北市立聯合醫院 | name |
| 機構地址 | Address | 臺北市大同區鄭州路１４５號 | address |
| 電話區域號碼 | Area Code | 02 | phone_area_code |
| 電話號碼 | Phone Number | 25553000 | phone_number |
| 特約類別 | Contract Category | 2 | contract_category |
| 型態別代碼 | Facility Type Code | 01 | type_code |
| 醫事機構種類 | Facility Kind | A | facility_kind |
| 終止合約或歇業日期 | Termination or Closure Date | 20240620 | termination_date |
| 原始合約起始日期 | Original Contract Start Date | 20050101 | start_date |
