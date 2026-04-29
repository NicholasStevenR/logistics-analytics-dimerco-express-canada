# Project 1: Taiwan-Canada Air Freight — LCC Consolidation vs. Spot Rate & Transit Time
**Dimerco Express Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses Taiwan-Canada air freight rate dynamics and transit time performance for Dimerco Express Canada's Taiwan-origin electronics and semiconductor corridor, comparing LCC (Less-than-Cargo-Charter / low-cost consolidation) rates against volatile spot market pricing over a 24-month observation window. Dimerco's position as Taiwan's largest freight forwarder gives it a distinct operational profile on this lane: the LCC consolidation network provides rate stability that individual spot bookings cannot match, and this analysis quantifies the premium that non-contracted shippers pay during the September-October typhoon surge window.

## Chart 1: Taiwan-Canada Air Freight — LCC Consolidation vs. Spot Market Rate (USD/kg)

The line chart tracks monthly freight rates for both Dimerco's LCC consolidation product (teal, solid) and the Taiwan Taoyuan International Airport spot market rate (red, dashed) across all 24 months. The shaded area between the lines where spot exceeds consolidation represents the premium that spot-reliant shippers pay.

**LCC consolidation rates** held in a remarkably stable band of **USD 3.60–4.10/kg** across the full 24-month period. This stability is the core commercial proposition of Dimerco's consolidation model: by aggregating Taiwan-origin cargo across multiple shippers into consolidated loads, Dimerco secures pre-committed belly-hold and charter capacity with carriers including EVA Air Cargo, China Airlines Cargo, and CX Cargo — providing rate predictability that individual shippers cannot achieve independently through spot market bookings.

**Spot air freight rates** were significantly more volatile, trading in a USD 3.40–4.50/kg range for most of the observation period. However, two September typhoon events produced sharp spot rate surges that illustrate the cost risk of spot reliance:

**September Year 1** saw spot rates spike to **USD 6.80/kg** — a premium of approximately USD 2.70–3.20/kg over prevailing LCC consolidation rates. Typhoon-season disruptions at Taoyuan Airport — including ground stop windows, flight rerouting to Kaohsiung, and freighter delay cascades from typhoon-impacted loading schedules — sharply reduce available cargo capacity during the late-September and early-October period, driving spot rate premiums that can persist for two to four weeks.

**September Year 2** produced a comparable spike to **USD 6.50/kg**, confirming the structural annual nature of Taiwan's typhoon season air freight disruption. **October Year 1** (USD 6.20/kg) and **October Year 2** (USD 5.90/kg) show gradual rate dissipation as typhoon-disrupted capacity gradually normalised.

## Chart 2: Quarterly Transit Time — Air vs. Ocean Comparison

The grouped bar chart presents quarterly average transit times for air (red bars, left axis) and ocean (navy bars, right axis) across the eight quarters of the observation period.

**Air transit times** ranged from **2.8 to 3.4 days** across all eight quarters — reflecting the high schedule reliability of Taiwan-Canada air services (Taoyuan to Toronto via Vancouver gateway) and the consistent CBSA air release processing times at YYZ. The quarterly variance is modest and driven primarily by seasonal slot allocation changes rather than any systematic service quality variation.

**Ocean transit times** ranged from **22 to 26 days** — a four-day variance that is larger in absolute terms but small relative to the transit duration. The Taiwan-Canada ocean corridor (primarily via Vancouver) benefits from relatively stable sailing schedules on the Trans-Pacific Southeast Asia (TSEA) service loops operated by major carriers including Evergreen, Yang Ming, and Wan Hai.

The two-axis presentation emphasises the scale of the mode selection tradeoff: at baseline LCC consolidation rates of USD 3.60–4.10/kg, the air-ocean cost gap of approximately USD 3.00/kg on a standard 500 kg electronics consignment represents USD 1,500 per shipment — justifying air selection only for genuinely time-critical cargo.

## Analytical Insights

The September typhoon window creates a predictable annual planning challenge. For Dimerco's Taiwan-origin clients, the most effective mitigation strategy is to advance Taiwan shipments with Q4 delivery requirements so they depart on August or early September sailings/flights — before typhoon season peaks — rather than accumulating bookings that would naturally fall in the September-October window. A proactive pre-typhoon season review of Q4 Taiwan-origin shipment schedules, conducted in July, allows clients to pull forward booking windows before rate surges materialise.

The LCC consolidation rate advantage over spot during the typhoon window — USD 2.70–3.20/kg — provides a compelling ROI calculation for clients considering whether to enrol in Dimerco's consolidation programme. A client moving 5,000 kg of Taiwan-origin electronics in September pays approximately USD 18,000 more under spot booking than under a consolidation arrangement — a saving that easily exceeds the annual consolidation programme commitment for any shipper with regular Taiwan-origin volumes.

The transit time comparison also supports a specific recommendation for clients choosing between modes: for Taiwan-origin semiconductor and electronics cargo where a 3-4 day air transit versus a 22-26 day ocean transit creates a meaningful inventory carrying cost difference, the break-even analysis should include not only the freight rate differential but also the capital cost of the inventory in transit. High-value semiconductor cargo (where declared values can exceed CAD 500 per kilogram) may justify air selection on inventory carrying cost grounds alone, even at standard non-typhoon LCC rates.

## Skills Demonstrated

This project demonstrates proficiency in air freight rate analysis, LCC consolidation programme economics, typhoon season contingency planning, and mode-selection analytics for the Taiwan-Canada trade lane. The dual-chart structure — monthly rate trends with event annotation alongside quarterly transit time comparison — mirrors the format used in shipper procurement RFQ analysis and carrier performance reviews. Technical execution used Python with NumPy (seeded simulation, controlled typhoon event injection) and Matplotlib (dual line chart with fill-between premium shading, twin-axis grouped bar chart for transit time).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
