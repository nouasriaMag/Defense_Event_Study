# Review of the 2027-01-01 corrections

Made before any returns.

## Old and new event counts

```
       before holdout                holdout             
                  old       new          old      new    
                  all  big  all  big     all big  all big
ticker                                                   
AVAV               18   18   16   16       3   3    0   0
GD                267   47  181   18      23   4   17   2
HII                53   32   45   25       7   3    7   3
KTOS               23   23   16   16       1   1    1   1
LMT               428   91  331   76      57  10   42   3
NOC               251   34  182   27      28   6   22   4
RTX               199   29  144   27      56  16   36   9
ALL              1239  274  915  205     175  43  125  22

big dropped 69 added 0
same event, value changed
              announced       value_o         value
ticker day0                                        
GD     1446  2018-09-27  4.369736e+09  3.904736e+09
KTOS   886   2016-07-08  4.084884e+07  7.322399e+06
LMT    1448  2018-10-01  6.442579e+08  6.317579e+08
       1505  2018-12-21  3.470834e+09  3.378834e+09
       1762  2019-12-31  2.099022e+09  1.926812e+09
       1783  2020-01-31  2.811833e+09  4.738330e+08
       2076  2021-03-31  7.029156e+08  6.104655e+08
       2892  2024-06-28  5.400753e+09  5.278303e+09
       2954  2024-09-26  5.332410e+08  4.222445e+08
       2995  2024-11-22  8.792729e+08  8.699471e+08
RTX    2139  2021-06-30  4.207293e+08  3.930350e+08
       2634  2023-06-20  1.215154e+09  1.151111e+09
       2914  2024-07-31  2.222092e+09  2.089200e+09
              announced         value  surprise
ticker day0                                    
AVAV   2933  2024-08-27  9.900000e+08  1.381293
KTOS   2165  2021-08-06  3.380715e+08  0.452149
       1258  2017-12-28  9.300000e+07  0.139076
GD     1406  2018-08-01  3.900000e+09  0.125916
KTOS   1291  2018-02-15  8.107700e+07  0.121246
GD     2007  2020-12-18  4.620000e+09  0.117408
KTOS   2646  2023-07-07  9.500000e+07  0.105755
GD     1865  2020-05-29  3.457544e+09  0.087866
       1254  2017-12-21  2.675461e+09  0.085333
KTOS   2072  2021-03-25  6.072931e+07  0.081221
GD     1550  2019-02-28  2.714289e+09  0.074995
LMT    1310  2018-03-15  3.531927e+09  0.069188
GD     1873  2020-06-10  2.581544e+09  0.065605
KTOS   1688  2019-09-16  3.500000e+07  0.056634
LMT    2329  2022-03-31  3.309432e+09  0.049362
RTX    1199  2017-10-04  2.740748e+09  0.047878
GD     2574  2023-03-23  1.796323e+09  0.045584
KTOS   775   2016-01-29  3.700000e+07  0.042627
LMT    2073  2021-03-26  2.774144e+09  0.042419
NOC    2262  2021-12-23  1.382320e+09  0.037564
LMT    1619  2019-06-07  1.808546e+09  0.033640
       1069  2017-03-30  1.588571e+09  0.033622
GD     1951  2020-09-30  1.293535e+09  0.032873
AVAV   1442  2018-09-21  8.868341e+06  0.032718
LMT    2139  2021-06-30  1.815429e+09  0.027760
NOC    2097  2021-04-30  9.591042e+08  0.026063
GD     1782  2020-01-30  8.830000e+08  0.024397
       2240  2021-11-22  8.292358e+08  0.021865
NOC    1248  2017-12-13  4.446000e+08  0.018141
GD     813   2016-03-24  5.498741e+08  0.017474
HII    1878  2020-06-17  1.455987e+08  0.016361
GD     950   2016-10-07  5.087097e+08  0.016165
NOC    1656  2019-07-31  4.815767e+08  0.016002
LMT    1050  2017-03-03  7.500000e+08  0.015874
GD     2033  2021-01-28  6.120000e+08  0.015553
NOC    2409  2022-07-27  5.338647e+08  0.014968
LMT    1465  2018-10-24  7.174108e+08  0.014054
GD     528   2015-02-05  4.150000e+08  0.013294
       1531  2019-01-31  4.021638e+08  0.012984
LMT    2857  2024-05-08  8.613332e+08  0.012747
HII    2053  2021-02-26  1.171931e+08  0.012519
GD     2538  2023-01-31  4.815789e+08  0.012519
       2613  2023-05-18  4.899598e+08  0.012433
       2834  2024-04-05  5.188284e+08  0.012274
HII    2239  2021-11-19  1.136943e+08  0.012146
GD     691   2015-09-29  3.580000e+08  0.011604
HII    2088  2021-04-19  1.071940e+08  0.011451
GD     1915  2020-08-10  4.282300e+08  0.010883
       1494  2018-12-06  3.228557e+08  0.010424
       524   2015-01-30  3.016400e+08  0.009662
LMT    1089  2017-04-28  3.968183e+08  0.008399
GD     1640  2019-07-09  2.961000e+08  0.008181
       1122  2017-06-15  2.500000e+08  0.007974
HII    2254  2021-12-13  7.086633e+07  0.007570
GD     2395  2022-07-07  2.801127e+08  0.007282
HII    1841  2020-04-24  6.407642e+07  0.007200
LMT    2470  2022-10-21  4.768140e+08  0.007112
GD     2840  2024-04-15  2.968620e+08  0.007023
LMT    1420  2018-08-21  3.563000e+08  0.006980
       1070  2017-03-31  3.069519e+08  0.006497
HII    2252  2021-12-09  6.042546e+07  0.006455
LMT    2390  2022-06-29  4.291743e+08  0.006401
GD     1897  2020-07-15  2.490000e+08  0.006328
       2201  2021-09-28  2.300000e+08  0.006065
RTX    2146  2021-07-12  3.430373e+08  0.006062
NOC    2955  2024-09-27  2.307024e+08  0.005872
GD     773   2016-01-27  1.707204e+08  0.005534
NOC    2003  2020-12-14  1.771152e+08  0.005234
LMT    746   2015-12-16  2.293810e+08  0.005030
```

## Same contract, different amount (only the first is in the main test)

```
16 contracts 38 rows

### GD SPRDL1-18-C-0101
  2017-12-27 $      9,806,330 0.03% first | awarded a $9,806,330 firm-fixed-price contract for observation windows. This is a one-year contract with a one-year option period that was exercised at time of award. This was a sole-source acquisition using justification 10 U.S. Code 2304 (c)(1). Locations of performance are Michigan and Florida, with a Sept. 30, 2020, performa
  2018-05-04 $     13,073,396 0.04% later | awarded a $13,073,396 firm-fixed-price contract for display optoelectronics. This is a 20-month supply contract with one option period that was exercised at time of award. This was a sole-source acquisition using justification 10 U.S. Code. 2304 (c)(1), as stated in Federal Acquisition Regulation 6.302-1. Locations of performanc

### GD W52P1J-17-C-0024
  2017-03-29 $     63,675,285 0.20% first | awarded a $63,675,285 firm-fixed-price contract for 120mm M1002 new production cartridges, 120mm M865 recapitalized cartridges, and 120mm M1002 recapitalized cartridges for 120mm tank training ammunition. Bids were solicited via the Internet with two received. Work will be performed in St. Petersburg, Florida, with an estimated 
  2021-03-30 $     65,312,044 0.17% later | awarded a $65,312,044 firm-fixed-price contract to procure 120 mm M1002 new production cartridges and 120 mm M865A1 new production cartridges for the 120 mm Tank Training Ammunition program. Bids were solicited via the internet with two received. Work will be performed in St. Petersburg, Florida, with an estimated completion dat

### HII N00024-16-C-2427
  2016-06-30 $    272,467,161 3.88% first | awarded a $272,467,161 fixed-price-incentive contract for the planning, advanced engineering, and procurement of long lead time material in support of one amphibious assault ship (LHA 8). This contract includes options, which, if exercised, would bring the cumulative value to $3,133,852,637. Work will be performed in Pascagoula,
  2021-12-09 $     60,425,462 0.65% later | awarded a $60,425,462 not-to-exceed undefinitized contract action for integration of four Joint Strike Fighter engineering change proposals in support of one amphibious assault ship (General Purpose) replacement (LHA(R)) Flight 1 Ship (LHA 8). Work will be performed in Pascagoula, Mississippi (72%); Chesapeake, Virginia (25%); a

### HII N00024-20-C-2437
  2020-04-30 $    187,469,732 2.11% first | awarded an $187,469,732 not-to-exceed undefinitized contract action for long lead time material and associated engineering and design activities in support of one Amphibious Assault Ship Replacement (LHA(R)) Flight 1 Ship and LHA 9. Work will be performed in Pascagoula, Mississippi (33%); Beloit, Wisconsin (23%); Brunswick, Geor
  2020-05-15 $     16,931,540 0.19% later | awarded $16,931,540 for a not-to-exceed, undefinitized contract action for long-lead-time material in support of one Amphibious Assault Ship (General Purpose) Replacement (LHA(R)) Flight 1 ship (LHA 9). Work will be performed in Erie, Pennsylvania (47%); Tacoma, Washington (22%), Pascagoula, Mississippi (17%); Sheffield, United 
  2020-06-17 $    145,598,728 1.64% later | awarded $145,598,728 for a not-to-exceed, undefinitized contract action for long lead time material in support of one Amphibious Assault Ship (General Purpose) Replacement (LHA(R)) and Flight 1 Ship (LHA 9). Work will be performed in Milwaukee, Wisconsin (42%); Baltimore, Maryland (24%); Pascagoula, Mississippi (17%); Cranberry 
  2021-02-26 $     80,245,393 0.86% later | awarded an $80,245,393 not-to-exceed undefinitized contract action for long lead time material (LLTM) in support of one Amphibious Assault Ship (General Purpose) Replacement (LHA(R)) Flight 1 Ship (LHA 9). This action will be the fourth increment of LLTM awarded to Huntington Ingalls Industries under contract N00024-20-C-2437. W
  2021-04-19 $    107,194,022 1.15% later | awarded a $107,194,022 not-to-exceed, undefinitized contract action for long lead-time material (LLTM) in support of one Amphibious Assault Ship Replacement (LHA(R)) Flight 1 Ship (LHA 9). This action will be the fifth increment of LLTM awarded to Huntington Ingalls Industries under contract N00024-20-C-2437. Work will be perfor
  2021-11-19 $    113,694,258 1.21% later | awarded an $113,694,258 not-to-exceed undefinitized contract action for long lead time material (LLTM) in support of one amphibious assault ship (general purpose) replacement (LHA(R)) Flight 1 Ship (LHA 9). This action will be the sixth increment of LLTM awarded to HII under contract N00024-20-C-2437 executed on April 30, 2020. 
  2021-12-13 $     70,866,327 0.76% later | awarded a $70,866,327 not-to-exceed, undefinitized contract action for long lead time material (LLTM) in support of one amphibious assault ship (general purpose) replacement (LHA(R)) Flight 1 Ship (LHA 9). This action will be the seventh increment of LLTM awarded to HII under contract (N00024-20-C-2437) executed on April 30, 202

### LMT FA8553-20-C-0001
  2019-10-24 $     12,437,030 0.02% first | awarded a not-to-exceed $12,437,030 undefinitized contractual action contract for C-130-J support. The contract will provide long term sustainment (LTS) for France's C-130-J aircraft. Critical components of LTS support include program management support; spares, supply support services; support equipment; diminishing manufacturi
  2021-05-05 $     51,000,000 0.08% later | awarded a $51,000,000 firm-fixed-price, cost-plus-fixed-fee contract in support of the French Air Force for long-term sustainment of C-130 aircraft. This contract provides for the program management, field service representatives, travel and per diem, data, replenishment of spares and other sustainment tasks. Work will be perfor

### LMT HQ0147-16-C-0011
  2015-10-21 $    784,289,883 1.72% first | awarded a $784,289,883 fixed-price incentive contract with options to develop, deploy, test, and operate a Long Range Discrimination Radar (LRDR). The LRDR will provide persistent discrimination capability to the Ballistic Missile Defense system to support the defense of the homeland. Work will be performed in Moorestown, New Je
  2024-06-28 $    122,449,643 0.18% later | awarded a noncompetitive, cost-plus-incentive-fee, and cost-plus-fixed-fee contract with a total value of $122,449,643. Under this contract extension, Lockheed Martin will continue systems development, sustainment, and test support of the Long-Range Discrimination Radar. The work will be performed in Moorestown, New Jersey; and 
  2024-11-22 $      9,325,795 0.01% later | awarded a noncompetitive, firm-fixed-price contract with a total value of $9,325,795. Under this contract, Lockheed Martin will provide sustainment spares in support of the Long-Range Discrimination Radar. The work will be performed in Moorestown, New Jersey; Clearwater Florida; and Clear, Alaska. The performance period is Nov. 

### LMT N00019-18-C-1004
  2017-11-09 $     34,622,661 0.07% first | awarded a $34,622,661 cost-plus-fixed-fee contract for weapons capabilities technology maturation and risk reduction pre-engineering, manufacturing and development activities for dual-capability F-35 Lightning II joint strike fighter aircraft and small-diameter bomb 2 (SDB-II) in support of the Marine Corps and Air Force. Work w
  2018-04-02 $    211,295,230 0.41% later | awarded a $211,295,230 cost-plus-fixed-fee contract for Block 4.1 common capabilities pre-modernization efforts in support of the F-35 Lightning II preliminary design review in support of the Air Force and international partners. Work will be performed in Fort Worth, Texas, and is expected to be completed in July 2019. Fiscal 20

### LMT N00019-19-C-0010
  2018-11-15 $     83,100,000 0.16% first | awarded a not-to-exceed value $83,100,000 undefinitized contract action. This contract provides for the development, integration, certification, and testing of dual capable aircraft capability to include hardware and software into the Air Force F-35A. Work will be performed in Fort Worth, Texas (70 percent); Edwards Air Force Ba
  2019-06-07 $  1,808,545,655 3.36% later | awarded a $1,808,545,655 cost-plus-incentive-fee, cost-plus-award-fee, cost-plus-fixed-fee contract for continued design maturation and development of Block 4 capabilities in support of the F-35 Lightning II Phase 2.3 Pre-Modernization for the Air Force, Navy, Marine Corps; and non-U.S. Department of Defense (DoD) participants. 

### LMT N00019-20-C-0009
  2019-11-26 $    327,950,000 0.61% first | awarded a $327,950,000 fixed-price-incentive-firm-target advance acquisition contract to procure long lead material, parts and components in support of the Lot 15 production and delivery of 48 F-35A Lightning II aircraft for the Air Force. Work will be performed in Fort Worth, Texas (35%); El Segundo, California (25%); Warton, U
  2019-12-31 $    172,210,000 0.32% later | awarded a not-to-exceed $172,210,000 fixed-price-incentive-firm target, advance acquisition contract. This contract procures long lead materials, parts components and effort for the production of 28 lot 15 F-35 aircraft for the Navy and Marine Corps. Work will be performed at Fort Worth, Texas (35%), El Segundo, California (25%)

### LMT N00019-21-C-0020
  2020-12-28 $  1,287,572,649 2.15% first | awarded a $1,287,572,649 cost-plus-fixed-fee, cost-plus-incentive-fee, fixed-price-incentive-firm undefinitized contract. This contract procures recurring logistics services, including ground maintenance activities, action request resolution, depot activation activities, automatic logistics information system operations and main
  2021-06-30 $  1,803,683,878 2.76% later | awarded a not-to-exceed $1,803,683,878 cost-plus-fixed-fee, cost-plus-incentive-fee, and fixed-price-incentive-firm undefinitized contract action. This contract provides for the procurement of recurring logistics services for delivered F-35 Lightning II Joint Strike Fighter air systems in support of the Air Force, Marine Corps, 

### LMT N00030-16-C-0100
  2016-07-14 $     21,750,000 0.05% first | awarded a $21,750,000 unpriced-letter contract for long lead material and the labor, planning and scheduling necessary to support the fiscal 2017 Trident II D5 missile production schedule. Work will be performed at Sunnyvale, California, with an expected completion date of Sept. 30, 2021. Fiscal 2016 weapons procurement (Navy) c
  2017-08-09 $     22,150,000 0.05% later | awarded a $22,150,000 unpriced-letter contract for long lead material and the labor, planning and scheduling necessary to support the fiscal 2018 Trident II D5 missile production schedule. Work will be performed at Sunnyvale, California, with an expected completion date of Sept. 30, 2022. Fiscal 2017 weapons procurement (Navy) f

### NOC FA8726-17-C-0011
  2017-07-12 $     41,295,387 0.17% first | awarded a $41,295,387 firm-fixed-price, cost-reimbursable contract in support of the Battlefield Airborne Communications Node E-11A platform maintenance requirement. This contract provides for logistics product support for four E-11A modified Bombardier BD-700 Global aircraft, as well as subsystems and support equipment in suppo
  2019-01-22 $     44,428,104 0.17% later | awarded a $44,428,104 service firm-fixed-price, cost-reimbursable contract in support of the Battlefield Airborne Communications Node E-11A platform maintenance requirement. This contract provides for logistics product support for four E-11A modified Bombardier BD-700 Global aircraft, as well as subsystems and support equipment 

### NOC HQ0857-20-9-0003
  2019-10-29 $     20,000,000 0.07% first | awarded a firm-fixed-price prototype award with a total value of $20,000,000 through the Missile Defense Agency's authority under 10 U.S. Code § 2371b. This prototype award was competitively solicited via publication through the Space Enterprise Consortium Other Transaction Agreement between Space and Missile Systems Center and 
  2021-01-22 $    155,030,206 0.46% later | awarded a firm-fixed-price prototype award with a total value of $155,030,206 through the Missile Defense Agency’s authority under 10 U.S. Code § 2371b. This prototype award was competitively solicited among awardees of the Hypersonic and Ballistic Tracking Space Sensor Phase IIA effort, which was competitively awarded as a prot

### NOC N32253-25-C-0003
  2024-11-26 $      7,949,426 0.02% first | awarded a $7,949,426 firm-fixed-price contract for maintenance repair and of a Virginia class submarine. Work will be performed at Joint Base Pearl Harbor-Hickam, Hawaii, and is expected to be completed by July 2026. Fiscal 2025 operations and maintenance (Navy) funds in the amount of $7,949,426 will be obligated at the time of 
  2024-12-02 $      7,929,826 0.02% later | awarded a $7,929,826 firm-fixed-price contract for maintenance repair and of a Virginia class submarine. Work will be performed at Joint Base Pearl Harbor-Hickam, Hawaii, and is expected to be completed by July 2026. Fiscal 2025 operations and maintenance (Navy) funds in the amount of $7,949,426 will be obligated at the time of 

### RTX N00019-26-C-0112
  2025-11-28 $  1,606,190,091 1.99% first | awarded a not-to-exceed $1,606,190,091 cost, cost-plus-fixed-fee, cost-plus-incentive-fee, and fixed-price-incentive-fee undefinitized contract for recurring sustainment support, program management, financial and administrative activities, propulsion integration, replenishment spare part buys, engineering support, material manag
  2026-11-25 $  2,525,033,340 2.85% later | awarded a $2,525,033,340 undefinitized contract action with cost-plus-fixed-fee, cost-plus-incentive-fee, cost, and fixed-price-incentive-fee contract line items for F135 propulsion-system sustainment supporting F-35 Lightning II aircraft (N0001926C0112). The effort provides global unit- and depot-level maintenance, repair, engi

### RTX W9124P-19-9-0001
  2022-07-13 $    353,930,171 0.55% first | awarded a $353,930,171 cost-plus-fixed-fee contract to procure additional lower tier air and missile defense sensor radar prototypes. Bids were solicited via the internet with two received. Work will be performed in Huntsville and Redstone Arsenal, Alabama; Tuscon, Arizona; Anaheim Hills, El Segundo and San Diego, California; Fo
  2022-10-25 $    122,000,000 0.19% later | awarded a $122,000,000 cost-plus-fixed-fee contract for the Lower Tier Air and Missile Defense Sensor pre-planned product improvement Increment III effort. Bids were solicited via the internet with two received. Work will be performed in Huntsville and Redstone Arsenal, Alabama; Tucson, Arizona; Anaheim Hills, El Segundo and San
```

## 30 largest events before the holdout

### 1. HII 2018-09-27 day0 2018-09-28 $5,104,668,778 68.60% stale=False

> **N00024-18-C-2307** Huntington Ingalls Industries, Pascagoula, Mississippi, is awarded a $5,104,668,778 fixed-price-incentive, firm target multiyear contract for construction of six DDG 51 class ships, two in fiscal 2018 and one each in fiscal 2019 through 2022. This contract includes options for engineering change proposals, design budgeting requirements, and post-delivery availabilities on the awarded firm multiyear ships, which, if exercised, would bring the cumulative value of this contract to $5,253,076,779. This contract includes options for construction of additional DDG 51 class ships. These options may be subject to future competitive actions in accordance with the terms and conditions of the contract, and therefore the dollar values are considered source selection sensitive information and will not be made public at this time (see 41 U.S. Code 2101, et seq., Federal Acquisition Regulation (FAR) 2.101 and FAR 3.104). Work will be performed in Pascagoula, Mississippi (91 percent); Erie, Pennsylvania (1 percent); and other locations below 1 percent (collectively totaling 8 percent), and is expected to be completed by April 2029. Fiscal 2018 shipbuilding and conversion (Navy) funding in the amount of $1,712,643,749 will be obligated at time of award and will not expire at the end of the current fiscal year. This contract was procured via a limited competition between Huntington Ingalls Inc. and Bath Iron Works pursuant to 10 U.S. Code 2304 (c) (3) and FAR 6.302-3 (Industrial Mobilization), with two offers received. The Naval Sea Systems Command, Washington, District of Columbia, is the contracting activity (N00024-18-C-2307).

### 2. HII 2024-09-24 day0 2024-09-25 $5,798,767,376 50.63% stale=False

> **N00024-24-C-2473** Huntington Ingalls Inc., Pascagoula, Mississippi, is awarded a $5,798,767,376 fixed-price incentive (firm-target) contract for detail, design, and construction (DD&C) of three amphibious transport dock ships (LPD) Flight II (LPD 33, LPD 34, and LPD 35). Work will be performed in Pascagoula, Mississippi (79%); Crozet, Virginia (4%); Beloit, Wisconsin (2%); Menomonee Falls, Wisconsin (1%); Gulfport, Mississippi (1%); Peoria, Illinois (1%); Ayer, Massachusetts (1%)7; and other locations less than 1% (11%), and is expected to be completed by September 2035. Fiscal 2024 shipbuilding and conversion (Navy) funds in the amount of $449,000,000 (99%); and fiscal 2021 shipbuilding and conversion (Navy) funds in the amount of $1,000,000 (1%), will be obligated at time of award and will not expire at the end of the current fiscal year. This contract was not competitively procured in accordance with 10 U.S. Code 2304(c)(1) and 10 U.S. Code 3204(a)(1) (only one responsible source and no other supplies or services will satisfy agency requirements). Naval Sea Systems Command, Washington, D.C., is the contracting activity (N00024-24-C-2473).

### 3. HII 2015-06-05 day0 2015-06-08 $3,352,611,760 48.19% stale=False

> **N00024-15-C-2114** Huntington Ingalls Inc., Newport News, Virginia, is being awarded a $3,352,611,760 fixed-price-incentive-firm target contract for all remaining detail design and construction (DD&C) efforts for aircraft carrier USS John F. Kennedy (CVN 79). This new contract award, along with simultaneously awarded modification N00024-09-C-2116, will provide all design and construction services and material for the construction of CVN 79, including necessary research studies; engineering; design; related development efforts; detail design and procurement of material; construction; life cycle support; logistics data and other data to support the DD&C of CVN 79. Work will be performed in Newport News, Virginia, and is expected to be complete by June 2022. Fiscal 2011, 2013, 2014, and 2015 shipbuilding and conversion (Navy) and fiscal 2015 research, development, test and evaluation funding in the amount of $188,031,383 will be obligated at time of award and funds will not expire at the end of the current fiscal year. The contract was not competitively procured in accordance with FAR 6.302-1 - only one responsible source and no other supplies or services will satisfy agency requirements. The Naval Sea Systems Command, Washington Navy Yard, Washington, District of Columbia, is the contracting activity (N00024-15-C-2114).

### 4. HII 2017-09-01 day0 2017-09-05 $2,800,000,000 39.62% stale=False

> **N00024-17-C-2105** Huntington Ingalls Inc. (HII-INC), Newport News, Virginia, is being awarded a $2,800,000,000 cost-plus-incentive fee contract for USS George Washington (CVN 73) Refueling Complex Overhaul. Work will be performed in Newport News, Virginia, and is expected to be completed by August 2021. Fiscal 2017 and 2016 shipbuilding and conversion (Navy) funds in the amount of $1,449,741,444 and $56,868,846 respectively will be obligated at contract award and will not expire at the end of the current fiscal year. This contract was not competitively procured under the authority of 10 U.S. Code 2304(c)(1). HII-INC is the original building yard contractor for all ships of the CVN-68 class, the reactor planning yard, the lead design refueling yard, and the only private shipyard capable of refueling and overhauling nuclear powered aircraft carriers. Therefore, it is the only source with the knowledge, experience, and facilities required to accomplish this effort in support of the refueling and overhaul of CVN-73 without an unacceptable disruption of Navy-wide overhaul and repair schedule. The Naval Sea Systems Command, Washington Navy Yard, Washington, District of Columbia, is the contracting activity (N00024-17-C-2105).

### 5. NOC 2020-09-08 day0 2020-09-09 $13,293,562,839 39.28% stale=False

> **FA8219-20-C-0006** Northrop Grumman Systems Corp., Roy, Utah, has been awarded a $13,293,562,839 cost-plus-incentive-fee contract for a tested and fully qualified design of the Ground Based Strategic Deterrent (GBSD). The GBSD will replace the Minuteman III Intercontinental Ballistic Missile Weapon system. This contract will provide for the engineering and manufacturing of the GBSD. Work will be performed in Roy, Utah, and multiple other locations nationwide, and is expected to be completed February 2029. This award is the result of a competitive acquisition and one offer was received. Fiscal Year 2020 research, development, test and evaluation funds in the amount of $85,000,000 are being obligated at the time of award. Air Force Nuclear Weapons Center, Hill Air Force Base, Utah, is the contracting activity (FA8219-20-C-0006).

### 6. HII 2021-02-19 day0 2021-02-22 $2,994,237,224 31.99% stale=False

> **N00024-21-C-2106** Huntington Ingalls Industries’ Newport News Shipbuilding Division, Newport News, Virginia, is awarded a $2,994,237,224 cost-plus-incentive fee contract for the USS John C. Stennis (CVN 74) Refueling Complex Overhaul. This effort refuels, overhauls and modernizes USS John C. Stennis (CVN 74) to support the second half of its 50-year service life. Huntington Ingalls Industries’ Newport News Shipbuilding division is the original building yard contractor for all ships of the CVN 68 class. Work will be performed in Newport News, Virginia (94%); and Norfolk, Virginia (6%), and is expected to be completed by August 2025. Fiscal 2021 shipbuilding and conversion (Navy) funds in the amount of $1,048,000,000 will be obligated at time of award and will not expire at the end of the current fiscal year. In accordance with 10 U.S. Code 2304(c)(1), this contract was not competitively procured. Only one responsible source, Huntington Ingalls Industries, Inc., Newport News Shipbuilding Division, has the knowledge, experience and facilities required to accomplish this effort in support of the refueling and overhaul of CVN 74 without an unacceptable disruption of Navy-wide overhaul and repair schedule. The Naval Sea Systems Command, Washington, D.C., is the contracting activity (N00024-21-C-2106).

### 7. AVAV 2020-04-30 day0 2020-05-01 $75,930,901 24.16% stale=False

> **W31P4Q-20-C-0024** AeroVironment Inc,* Simi Valley, California, was awarded a $75,930,901 hybrid (cost-no-fee, cost-plus-fixed-fee, firm-fixed-price) contract to procure the Switchblade Weapon System. Bids were solicited via the internet with one received. Work will be performed in Simi Valley, California, with an estimated completion date of April 29, 2023. Fiscal 2019 missile procurement (Army) funds; and 2020 procurement (Marine Corps) funds in the amount of $75,930,901 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W31P4Q-20-C-0024).

### 8. AVAV 2022-11-09 day0 2022-11-10 $86,424,635 19.39% stale=False

> **W58RGZ-23-C-0007** AeroVironment Inc.,* Simi Valley, California, was awarded an $86,424,635 firm-fixed-price contract for the RQ-20B All Environment 3 and the Long Endurance Puma unmanned aircraft systems. Bids were solicited via the internet with one received. Work will be performed in Simi Valley, California, with an estimated completion date of Sept. 29, 2023. Fiscal 2023 operation and maintenance, Army funds in the amount of $86,424,635 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W58RGZ-23-C-0007).

### 9. GD 2017-09-21 day0 2017-09-22 $5,071,534,074 16.18% stale=False

> **N00024-17-C-2117** General Dynamics Electric Boat Corp., Groton, Connecticut, is being awarded a $5,071,534,074 cost-plus-incentive-fee with special incentives contract for the Integrated Product and Process Development design completion for the Columbia-class ballistic missile submarines (SSBNs). The contract also includes component and technology development, missile tube module and reactor compartment bulkhead prototyping and manufacturing efforts, and United Kingdom Strategic Weapon Support System kit manufacturing for the Columbia class ballistic missile submarines. This contract includes foreign military sales to the United Kingdom (14 percent). Work will be performed in Groton, Connecticut (77.4 percent); Newport News, Virginia (12.7 percent); and Quonset, Rhode Island (9.9 percent), and is expected to be completed by December 2031. Fiscal 2017 shipbuilding and conversion (Navy); fiscal 2017 research, design, test and evaluation (Navy); and United Kingdom funding in the amount of $175,101,310 will be obligated at the time of award and will not expire at the end of the current fiscal year. This contract was not competitively procured in accordance with 10 U.S. Code 2304(c)(1) - only General Dynamics Electric Boat currently possesses the entirety of the nuclear ballistic missile submarine design/engineering workforce and data environment to support completion of the highly specialized submarine design products and integration efforts required to meet all of the contemplated technical and schedule contract requirements. The Naval Sea Systems Command, Washington, District of Columbia, is the contracting activity (N00024-17-C-2117).

### 10. KTOS 2018-08-21 day0 2018-08-22 $108,959,357 14.49% stale=False

> **FA8678-18-C-0002** Kratos Unmanned Aerial Systems Inc., Sacramento, California, has been awarded a $108,959,357 firm-fixed-price contract, for Lot 14-16 production and contractor logistics support. Work will be performed at Sacramento, California, and is expected to be completed by Dec. 31, 2022. This award is the result of a sole-source acquisition. Fiscal 2018 aircraft procurement funds in the amount of $27,094,365 are being obligated at the time of award. Air Force Life Cycle Management Center, Eglin Air Force Base, Florida, is the contracting activity (FA8678‐18‐C‐0002).

### 11. GD 2018-09-27 day0 2018-09-28 $3,904,735,559 12.61% stale=False

> **N00024-18-C-2305** Bath Iron Works, Bath, Maine, is awarded a $3,904,735,559 fixed-price-incentive, firm target multiyear contract for construction of four DDG 51 class ships, one each in fiscal 2019 through 2022. This contract includes options for engineering change proposals, design budgeting requirements, and post-delivery availabilities on the awarded firm multiyear ships, which, if exercised, would bring the cumulative value of this contract to $4,030,194,579. This contract also includes options for construction of additional DDG 51 class ships. These options may be subject to future competitive actions in accordance with the terms and conditions of the contract, and therefore the dollar values are considered source selection sensitive information and will not be made public at this time (see 41 U.S. Code 2101, et seq., Federal Acquisition Regulation (FAR) 2.101 and FAR 3.104). Work will be performed in Bath, Maine (61 percent); Cincinnati, Ohio (5 percent); Atlanta, Georgia (4 percent); York, Pennsylvania (2 percent); Coatesville, Pennsylvania (2 percent); Falls Church, Virginia (2 percent); South Portland, Maine (1 percent); Walpole, Massachusetts (1 percent); Erie, Pennsylvania (1 percent); Charlottesville, Virginia (1 percent); and other locations below 1 percent (collectively totaling 20 percent), and is expected to be completed by June 2028. Fiscal 2018 shipbuilding and conversion (Navy) funding in the amount of $25,017,500 will be obligated at time of award and will not expire at the end of the current fiscal year. This contract was procured via a limited competition between Huntington Ingalls Inc. and Bath Iron Works pursuant to 10 U.S. Code 2304 (c) (3) and FAR 6.302-3 (Industrial Mobilization), with two offers received. The Naval Sea Systems Command, Washington, District of Columbia, is the contracting activity (N00024-18-C-2305).

### 12. KTOS 2024-11-13 day0 2024-11-14 $116,736,779 11.26% stale=False

> **FA2401-25-C-0004** Kratos Technology & Training Solutions Inc., San Diego, California, was awarded a $116,736,779 cost-plus-award-fee contract for advanced fire control ground infrastructure efforts. This contract provides for ground segment development associated with advanced fire control missions for the Space Development Agency. Work will be performed at Colorado Springs, Colorado; Herndon, and Chantilly, Virginia; and Huntsville, Alabama, and is expected to be completed by December 2029. This contract was a competitive acquisition, and seven offers were received. Fiscal 2024 research, development, test and evaluation funds in the amount of $6,300,000; and fiscal 2025 research, development, test and evaluation funds in the amount of $10,300,000, are being obligated at time of award. The Space Development Agency, Washington, D.C., is the contracting activity (FA2401-25-C-0004). (Awarded Nov. 8, 2024)

### 13. LMT 2020-04-30 day0 2020-05-01 $6,068,344,959 10.15% stale=False

> **W31P4Q-20-C-0023** Lockheed Martin Corp., Grand Prairie, Texas, was awarded a $6,068,344,959 firm-fixed-price contract for incidental services, hardware, facilities, equipment and all technical, planning, management, manufacturing and testing efforts to produce Phased Array Tracking Radar to Intercept on Target Advanced Capability-3 missiles, missile segment enhancement configuration and associated ground support equipment and spares. Bids were solicited via the internet with one received. Work will be performed in Huntsville, Alabama; Camden, Arkansas; Ocala, Florida; Chelmsford, Massachusetts; Grand Prairie and Lufkin, Texas; and Archbald, Pennsylvania, with an estimated completion date of June 30, 2027. Fiscal 2020 missile procurement (Army) funds in the amount of $6,068,344,959 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W31P4Q-20-C-0023).

### 14. NOC 2024-12-18 day0 2024-12-19 $3,459,276,000 8.80% stale=False

> **N00019-25-C-0130** Northrop Grumman Systems Corp., Melbourne, Florida, is awarded a $3,459,276,000 cost-plus-incentive-fee contract for the engineering and manufacturing development of the E-130J, formerly known as E-XX, Take Charge and Move Out (TACAMO) Weapon System in support of the TACAMO Recapitalization Program for the Navy. This contract provides for the design, development, and integration of mature subsystems, to include Collins Aerospace’s Very Low Frequency into the government-furnished C-130J-30 air vehicle. Additionally, this contract develops and procures integration laboratories, training courseware and devices, product support and initial spares, and test and delivery of three engineering development model aircraft. Finally, the contract directs Collins Aerospace and Lockheed Martin Corp., respectively, to be designated subcontractors to Northrop Grumman Systems Corp. to support integration and airworthiness. Work will be performed in Melbourne, Florida (35%); Marietta, Georgia (23%); Richardson, Texas (15%); Largo, Florida (8%); Oklahoma City, Oklahoma (6%); Orlando, Florida (2%); Indianapolis, Indiana (2%); Phoenix, Arizonia (1%); Torrance, California (1%); Clearwater, Florida (1%); Fort Wayne, Indiana (1%); San Antonio, Texas (1%); and various locations within the continental U.S. (4%), and is expected to be completed in December 2034. Fiscal 2025 research, development, test and evaluation (Navy) funds in the amount of $27,000,000; and fiscal 2024 research, development, test and evaluation (Navy) funds in the amount of $9,300,000, will be obligated at the time of award; $9,300,000 of which will expire at the end of the current fiscal year. This contract was competed, and two offers were received. Naval Air Systems Command, Patuxent River, Maryland, is the contracting activity (N0001925C0130).

### 15. AVAV 2017-09-27 day0 2017-09-28 $23,072,190 8.71% stale=False

> **W31P4Q-17-C-0193** AeroVironment,* Simi Valley, California, was awarded a $23,072,190 firm-fixed-price contract for hardware in support of Switchblade tactical missile system production. Bids were solicited via the Internet with one received. Work will be performed in Simi Valley, California, with an estimated completion date of Sept. 21, 2018. Fiscal 2015 Army funds in the amount of $11,304,973 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W31P4Q-17-C-0193).

### 16. HII 2024-01-26 day0 2024-01-29 $913,150,550 8.55% stale=False

> **N00024-24-C-2106** Huntington Ingalls Inc., Newport News, Virginia, was awarded a $913,150,550 cost-plus-incentive-fee and cost-plus-fixed-fee contract for advanced planning and long-lead-time material procurement to prepare and make ready for the accomplishment of the USS Harry S. Truman (CVN 75) Refueling and Complex Overhaul. Work will be performed in Newport News, Virginia and is expected to be completed by June 2026. Fiscal 2023 shipbuilding and conversion (Navy) funds in the amount of $250,000,000 will be obligated at time of award and will not expire at the end of the current fiscal year. This contract was not competitively procured in accordance with 10 U.S. Code 3204(a)(1), (only one responsible source and no other supplies or services will satisfy agency requirements). The Naval Sea Systems Command, Washington, D.C., is the contracting activity (N00024-24-C-2106). (Awarded Jan. 25, 2024)

### 17. LMT 2017-06-30 day0 2017-07-03 $3,823,331,006 8.09% stale=False

> **W58RGZ-17-C-0009** Sikorsky Aircraft Corp., Stratford, Connecticut, was awarded a $3,767,831,006 firm-fixed-price foreign military sales (Saudi Arabia) contract for a Black Hawk multi-year production effort to include associated services for program system management, engineering, technical data and publications. One bid was solicited and one bid received. Work will be performed in Stratford, Connecticut, with an estimated completion date of June 30, 2022. Fiscal 2010 and 2017 other funds in the amount of $1,136,857,218 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W58RGZ-17-C-0009).

> **W900KK-17-C-0040** Lockheed Martin Corp., Orlando, Florida, was awarded a $55,500,000 firm-fixed-price foreign military sales (Saudi Arabia) contract for the design, development, testing, managing, documenting, installing, and providing hardware, software, spares, and training for Saudi Arabian Ministry National Guard live fire ranges. Bids were solicited via the Internet with one received. Work will be performed in Orlando, Florida, with an estimated completion date of June 14, 2022. Fiscal 2010 other funds in the amount of $55,500,000 were obligated at the time of the award. U.S. Army Program Executive Office Simulation, Training and Instrumentation, Orlando, Florida, is the contracting activity (W900KK-17-C-0040).

### 18. LMT 2024-06-28 day0 2024-07-01 $5,278,302,998 7.81% stale=False

> **W31P4Q-24-C-0022** Lockheed Martin Corp., Grand Prairie, Texas, was awarded a $5,278,302,998 firm-fixed-price contract for Phased Array Tracking Radar to Intercept on Target Advanced Capability-3. Bids were solicited via the internet with one received. Work will be performed in Huntsville, Alabama; Clearwater, Florida; East Aurora, New York; Rocket Center, West Virginia; Vergennes, Vermont; Hollister, California; Wichita, Kansas; Lake Mary, Florida; Pinellas Park, Florida; Foothill Ranch, California; Ronkonkoma, New York; Camden, Arkansas; Chelmsford, Massachusetts; Lufkin, Texas; Ocala, Florida; Archibald, Pennsylvania; Lincoln, Nebraska; and Grand Prairie, Texas, with an estimated completion date of June 30, 2027. Fiscal 2024 missile procurement, Army funds and Foreign Military Sales funds in the amount of $5,278,302,998 were obligated at the time of the award. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W31P4Q-24-C-0022).

### 19. KTOS 2014-12-10 day0 2014-12-11 $72,367,482 7.61% stale=False

> **FA8678-15-C-0069** Composite Engineering Inc., Sacramento, California, has been awarded a $72,367,482 firm-fixed-price contract for Air Force Subscale Aerial Target Lots 11-13 production. Contractor will produce the AFSAT BQM-167A that will be used by the 53rd Weapons Evaluation Group to test and evaluate air-to-air and surface-to-air weapons systems. Work will be performed at Sacramento, California, and is expected to be completed by Dec. 31, 2017. This award is the result of a sole-source acquisition. Fiscal 2013 and 2014 Department of Defense procurement funds in the amount of $24,309,430 are being obligated at the time of award. Air Force Life Cycle Management Center, Eglin Air Force Base, Florida, is the contracting activity (FA8678-15-C-0069).

### 20. LMT 2018-12-21 day0 2018-12-24 $3,378,834,083 6.62% stale=False

> **W31P4Q-19-C-0011** Lockheed Martin Corp., Grand Prairie, Texas, was awarded a $3,378,834,083 fixed-price-incentive foreign military sales (Kuwait and Saudi Arabia) contract to produce Phased Array Tracking Radar to Intercept on Target Advanced Capability-3 missiles with associated ground support equipment and initial spares. One bid was solicited with one bid received. Work will be performed in Huntsville, Alabama; Camden, Arkansas; Ocala, Florida; Chelmsford, Massachusetts; Grand Prairie, Texas; and Lukin, Texas, with an estimated completion date of Dec. 31, 2024. Fiscal 2019 other procurement Army funds in the amount of $1,808,140,141 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W31P4Q-19-C-0011).

### 21. AVAV 2018-07-26 day0 2018-07-27 $17,600,123 6.49% stale=False

> **W911QY-18-C-0147** AeroVironment Inc.,* Simi Valley, California, was awarded a $17,600,123 firm-fixed-price foreign military sales (Norway) contract for RQ-20B Puma AE II U.S. Digital Data Link M1 and RQ-12A WASP Block IV U.S. Digital Data Link M1 systems and support. One bid was solicited with one bid received. Work will be performed in Monrovia, California, with an estimated completion date of July 25, 2019. Fiscal 2018 operations and maintenance Army funds in the amount of $17,500,123 were obligated at the time of the award. U.S. Army Contracting Command, Aberdeen Proving Ground, Maryland, is the contracting activity (W911QY-18-C-0147).

### 22. AVAV 2019-03-14 day0 2019-03-15 $17,356,084 6.40% stale=False

> **W911QY-19-C-0037** AeroVironment Inc.,* Simi Valley, California, was awarded a $17,356,084 firm-fixed-price Foreign Military Sales (Iraq) contract for Puma AE II C-Code International Digital Data Link systems. One bid was solicited with one bid received. Work will be performed in Simi Valley, California, with an estimated completion date of Oct. 18, 2021. Fiscal 2019 foreign military sales funds in the amount of $17,356,084 were obligated at the time of the award. U.S. Army Contracting Command, Aberdeen Proving Ground, Maryland, is the contracting activity (W911QY-19-C-0037).

### 23. KTOS 2019-11-21 day0 2019-11-22 $39,110,705 6.33% stale=False

> **FA4610-20-C-0003** Kratos RT Logic, Colorado Springs, Colorado, has been awarded a $39,110,705 firm-fixed-price contract for Global Geolocation Support Service (GGSS). GGSS is to provide Combined Space Operations Center (CSpOC) Electromagnetic Interference (EMI) Managers with EMI Resolution Services. These services include bandwidth monitoring, EMI notification, geolocation, aid in resolution and space situational awareness. The contractor shall be capable of providing 24 hours/7 days per week, 365 days per year services in C (4 – 8 GHz) and Ku (12 – 18 GHz), bands for all global areas between 70 degrees north latitude and 70 degrees south latitude. The contractor will accomplish continuous bandwidth monitoring services for government leased bandwidth on commercial satellites and bandwidth on Military Satellite Communication including bandwidth identified by the CSpOC. The contractor will provide timely EMI notifications and responses to assist the government in resolving interference events. Additionally, the contractor is required to operate and maintain an approved Secret Internet Protocol Router Network voice and data system, as well as other Combined Force Space Component Command (CFSCC)-approved secure voice and data systems to achieve timely transmission of classified data. The contractor will provide a Hyper Text Transfer Protocol Secure web portal capable of providing CFSCC timely and complete unclassified situation awareness of all assets being monitored to accommodate contractor and government real time communication and sharing of digital data products. Work will be performed at Colorado Springs, Colorado, and is expected to be completed by Nov. 30, 2020. This award is the result of a sole source acquisition. Fiscal 2020 operations and maintenance funds in the amount of $6,856,126 are being obligated at the time of the award. The 30th Contracting Squadron, Vandenberg Air Force Base, California, is the contracting activity (FA4610-20-C-0003).

### 24. KTOS 2023-01-31 day0 2023-02-01 $49,568,200 6.11% stale=False

> **N00019-23-C-0021** Kratos Unmanned Aerial Systems Inc., Sacramento, California, is awarded a $49,568,200 firm-fixed-price contract for the production and delivery of 55 full rate production Lot 4 BQM-177A Surface Launched Aerial Targets, to include associated 55 Rocket-Assisted Takeoff Attachment kits, 277 mission kits, as well as associated technical and administrative data for the Navy, and the governments of Canada and Australia. Work will be performed in Sacramento, California (50%); Dallas, Texas (20%); Fort Walton Beach, Florida (5%); Blacksburg, Virginia (4%); Santa Ana, California (2%); Newton, Kansas (2%); Concord, California (2%); Milwaukie, Oregon (2%); Chatsworth, California (2%); and various locations within the continental U.S. (11%), and is expected to be completed in April 2024. Fiscal 2023 weapons procurement (Navy) funds in the amount of $48,753,523; and fiscal 2021 weapons procurement (Navy) funds in the amount of $814,677 will be obligated at the time of award, $814,677 of which will expire at the end of the current fiscal year. This contract was not competitively procured pursuant to Federal Acquisition Regulation 6.302-1. The Naval Air Systems Command, Patuxent River, Maryland, is the contracting activity (N0001923C0021).

### 25. AVAV 2021-04-28 day0 2021-04-29 $21,779,908 5.93% stale=False

> **HR0011-21-C-0058** AeroVironment Inc.,* Simi Valley, California, was awarded a $21,779,908 cost-plus-fixed-fee completion contract for a Defense Advanced Research Projects Agency research project. Work will be performed in Simi Valley, California (74%); and Palo Alto, California (26%), with an expected completion date of October 2023. Fiscal 2020 research, development, test and evaluation funds in the amount of $84,085; and fiscal 2021 research, development, test and evaluation funds in the amount of $14,828,950 are being obligated at time of award. This contract was a sole-source acquisition. The Defense Advanced Research Projects Agency, Arlington, Virginia, is the contracting activity (HR001121C0058).

### 26. LMT 2018-08-14 day0 2018-08-15 $2,935,545,188 5.75% stale=False

> **FA8810-18-C-0005** Lockheed Martin Space Systems, Sunnyvale, California, has been awarded a $2,935,545,188 not-to-exceed undefinitized contract for three Next Generation Overhead Persistent Infrared Geosynchronous Earth Orbit Space Vehicles. This contract encompasses requirements analysis, design/development, critical path flight hardware procurement, early manufacturing, and risk reduction efforts leading to a system critical design review. Work will be performed in Sunnyvale, California, and is expected to be completed by April 30, 2021. This award is the result of a sole-source acquisition and is not a multiyear contract. Fiscal 2018 research, development, test and evaluation funds in the amount of $80,000,000 are being obligated at the time of award. Space and Missile Systems Center, Los Angeles Air Force Base, California, is the contracting activity (FA8810-18-C-0005).

### 27. AVAV 2022-04-14 day0 2022-04-18 $19,737,523 5.00% stale=False

> **W58RGZ-22-C-0045** AeroVironment Inc., Simi Valley, California, was awarded a $19,737,523 firm-fixed-price contract for RQ-20 Puma AE systems, reconnaissance surveillance and target acquisition kits, initial spares package, contractor logistics support and new equipment training for the country of Ukraine. Bids were solicited via the internet with one received. Work will be performed in Simi Valley, California, with an estimated completion date of May 30, 2022. Fiscal 2022 special funds in the amount of $19,737,523 were obligated at the time of the award. U.S. Army Contracting Command, Redstone Arsenal, Alabama, is the contracting activity (W58RGZ-22-C-0045). (Awarded April 12, 2022)

### 28. LMT 2024-09-27 day0 2024-09-30 $3,230,277,154 4.78% stale=False

> **FA8682-24-C-B001** Lockheed Martin Missiles and Fire Control, Orlando, Florida, was awarded a $3,230,277,154 firm-fixed-price, undefinitized contract action for a joint air-to-surface standoff missile and long-range anti-ship missile large lot procurement. This contract provides for the procurement of JASSM Lot 22 and Foreign Military Sales (FMS) missiles. Work will be performed in Orlando, Florida, and is expected to be completed by July 31, 2032. This contract involves FMS to Japan, the Netherlands, Finland, and Poland. This contract was a sole source acquisition. Fiscal 2024 (Air Force) missile procurement funds in the amount of $1,493,277,729; fiscal 2024 (Navy) weapon procurement funds in the amount of $176,250,000; fiscal 2024 (Air Force) operations and maintenance funds in the amount of $2,147,497; and FMS funds in the amount of $751,690,016, are being obligated at time of award. The Air Force Life Cycle Management Center, Eglin Air Force Base, Florida, is the contracting activity (FA8682-24-C-B001).

### 29. KTOS 2024-11-06 day0 2024-11-07 $48,000,000 4.63% stale=False

> **(no number)** Kratos S1 Inc., Colorado Springs, Colorado, was awarded a $48,000,000 full and open contract for geolocation global support services. This contract provides for support services to Space Forces Space electromagnetic interference managers and supporting elements with EMI resolution services. Work will be performed in Colorado Springs, Colorado, and is expected to be completed by Oct. 31, 2029. This contract was a competitive acquisition, and one offer was received. Fiscal 2025 operation and maintenance funds in the amount of $4,545,798 are being obligated at time of award. The 30th Contracting Squadron, Vandenberg Space Force Base, California, is the contracting activity (FA4610-24-R-0010).

### 30. KTOS 2019-05-28 day0 2019-05-29 $25,413,946 4.11% stale=False

> **N00019-19-C-1024** Kratos Unmanned Aerial Systems Inc., Sacramento, California, is awarded a $25,413,946 firm-fixed-price contract to procure 34 low-rate initial production Lot 3 BQM-177A Subsonic Aerial Targets and technical data. Work will be performed in Sacramento, California, and is expected to be completed March 2021. Fiscal 2019 weapons procurement (Navy) funds in the amount of $25,413,946 will be obligated at time of award, none of which will expire at the end of the current fiscal year. This contract was not competitively procured pursuant to Federal Acquisition Regulation 6.302-1. The Naval Air Systems Command, Patuxent River, Maryland, is the contracting activity (N00019-19-C-1024).
