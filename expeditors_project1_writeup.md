# Freight Rate Trend Analysis FAK/NAC — Ocean vs Air Cost per kg | Logistics Analytics Portfolio

**Employer:** Expeditors Canada | **Location:** Mississauga, ON
**Role:** Freight Forwarder / Import-Export Coordinator
**Candidate:** Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111

---

## Project Overview

This project develops a freight rate benchmarking and transit time analytics framework for Expeditors Canada's Canada-Asia trade lane operations, comparing ocean FCL freight costs (USD/kg) against air cargo rates over a 24-month period while simultaneously tracking total transit time from vessel departure through CBSA customs release. The analysis quantifies the cost-time tradeoff between ocean and air freight — the core modal selection decision that Expeditors Canada's freight coordinators make daily for clients with time-sensitive or cost-sensitive cargo programs. Understanding when air cargo becomes cost-competitive despite its higher per-kg rate is essential to Expeditors' value proposition as a provider of integrated ocean and air forwarding solutions.

## Trade Operations Context

Freight rate comparison between ocean FCL and air cargo is a foundational skill in international freight forwarding. Under FAK (Freight All Kinds) spot rates and NAC (Named Account Contract) pricing structures negotiated by Expeditors Canada, ocean FCL freight rates on the Asia-Canada trade lane typically range from USD 0.60–1.20/kg (inclusive of ocean freight, THC, and documentation fees), while air cargo all-in rates range from USD 3.50–6.00/kg depending on commodity density, AWB volume, and carrier yield management. The decision to route cargo via ocean vs. air is driven by three CIFFA-curriculum variables: the customer's delivery time requirement (relative to ocean transit of 18–28 days vs. air transit of 2–5 days plus CBSA processing), the cargo's value density (high-value electronics justify air's premium), and the Incoterms cost responsibility structure (under EXW and FCA, buyers control modal selection; under CIF, sellers bear freight cost and therefore the modal optimization decision). This project applies CIFFA knowledge in freight rate calculation, modal comparison analysis, and CBSA customs transit time benchmarking to a quantitative framework.

## Analytics Methodology

### Chart 1: Ocean vs Air Freight Rate per kg — Canada-Asia Lane

- **Metric:** Monthly average USD/kg for ocean FCL (primary route) and air cargo on the Canada-Asia (Shanghai/Busan to Vancouver/Toronto) trade lane, with a twin-axis overlay showing the air-ocean cost premium differential
- **Data Source:** Simulated 24-month freight rate data (ocean baseline USD 0.85/kg, air baseline USD 4.20/kg; both based on published trans-Pacific freight market benchmarks)
- **Key Features:** Dual line chart (NAVY for ocean, TEAL for air) with AMBER fill for cost premium differential; annotated rate spike events for operational discussion
- **Key Finding:** Months 8–9 recorded a Trans-Pacific ocean rate spike to USD 1.18/kg (+39% above the 24-month average), reflecting peak-season container shortage on the Asia-Canada corridor. This spike compressed the air-ocean cost premium to its minimum in the analysis period — triggering a modal shift advisory for Expeditors Canada clients with FCA and EXW cargo above USD 50/kg commodity value, where the time savings of air more than offset the reduced rate premium. Simultaneously, Q4 saw air cargo rates surge to USD 5.42/kg in month 12, driven by holiday peak season airfreight demand on Expeditors' DHL Express and IAG Cargo partner lanes.

### Chart 2: Average Total Transit Time (Days) — Ocean Canada-Asia

- **Metric:** Average total transit days from vessel departure (Asian origin port) to CBSA customs release (Toronto/Mississauga), benchmarked against a 30-day target and 35-day alert threshold
- **Benchmark:** Target: 30 days (standard Trans-Pacific FCL service); Alert: 35 days (indicative of port congestion or customs examination delays)
- **Key Finding:** Months 8–9 recorded peak transit delays of 36.2 and 34.8 days respectively — exceeding the alert threshold and coinciding with Trans-Pacific ocean rate spike. This congestion event translates directly to elevated port storage costs and missed delivery windows for Expeditors' Canadian importer clients — demonstrating the operational importance of CBSA PARS pre-clearance filing as a transit time mitigation strategy. With PARS, compliant B3 entries receive release authorization before vessel arrival, preventing examination queue delays.

## CIFFA Knowledge Demonstrated

This project demonstrates CIFFA curriculum knowledge across freight rate management and CBSA customs procedures. In freight rate management, it applies understanding of FAK/NAC rate structures, the Trans-Pacific freight market cycle, and the financial calculus of ocean vs. air modal selection under different Incoterms cost responsibility structures (CIF seller controls freight cost; FOB/EXW buyer controls modal selection). In CBSA customs transit time, it reflects knowledge of PARS pre-arrival clearance procedures, CBSA electronic EDI submission timelines (72 hours before vessel arrival for compliant B3 processing), and the factors that trigger CBSA examination queues (documentation deficiencies, targeting criteria, and port congestion examination capacity constraints). Together these competencies reflect the dual expertise required of a freight forwarding coordinator at Expeditors Canada.

## Operational Implications

For Expeditors Canada's forwarding coordinators, the freight rate spike analysis generates a concrete modal switch advisory protocol: when Trans-Pacific ocean FCL rates exceed USD 1.10/kg and transit time exceeds 33 days, proactively offer air cargo on the IAG Cargo or Cathay Pacific Cargo partner lanes for clients with commodity values above USD 40/kg — particularly for electronics, pharmaceuticals, and fashion under FCA or EXW Incoterms where buyers control freight cost optimization. The PARS pre-clearance compliance requirement is operationally critical: ensuring all documentation (HS classification, commercial invoice value, certificate of origin) is filed 72 hours before vessel ETA at Vancouver or Prince Rupert prevents the 6+ day clearance delays recorded in peak months, reducing total transit time back below the 30-day target.

## Technical Implementation

- **Language:** Python 3.x (NumPy, matplotlib)
- **Analytics Engine:** Dual-mode freight rate benchmarking and transit time threshold alerting pipeline
- **Visualization:** Dual-chart layout (11.5"x4"), twin-axis rate chart, professional NAVY/TEAL/AMBER brand colours
- **Output:** PNG charts embedded in ATS-clean PDF cover letter via Pillow aspect-ratio preservation

## Relevance to Expeditors Canada

Expeditors Canada's freight forwarding coordinators are responsible for advising clients on optimal modal selection across ocean, air, and ground modes while ensuring CBSA-compliant customs entry and competitive freight cost management. This project's freight rate benchmarking and transit time monitoring framework maps directly to those daily responsibilities — demonstrating the analytical and CIFFA-grounded trade knowledge that would support Expeditors Canada's Mississauga forwarding operations.
