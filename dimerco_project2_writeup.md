# Project 2: Cargo Insurance Claim Rate & Loss Ratio by Origin Country — Taiwan Typhoon Season
**Dimerco Express Canada | Freight Forwarding Analytics Portfolio**
*Nicholas Steven | nicholassteven@dal.ca | (782) 882-4111*

---

## Overview

This project analyses cargo insurance claim performance across Dimerco Express Canada's Asia-origin import portfolio, segmented by five origin countries and tracked over 24 months. The analysis identifies Taiwan as the highest-risk origin from an insurance perspective — driven by annual typhoon season events — and evaluates loss ratio performance against targets for each origin country to identify where insurance programme adjustments are warranted.

## Chart 1: Monthly Cargo Claim Rate vs. 2.0% ICC Target

The line chart tracks the monthly consolidated cargo claim rate across all five origin countries in Dimerco Canada's portfolio. The 2.0% ICC target and 4.5% high-risk threshold are marked as reference lines, with the high-risk zone shaded.

For most of the 24-month window, the claim rate held in a range consistent with or slightly above the ICC target, reflecting sound general packing and handling practices across Dimerco's consolidation network. However, two September typhoon events produced pronounced claim rate spikes:

**September Year 1** recorded a claim rate of **5.4%** — well above the 4.5% high-risk threshold. Taiwan typhoon season (August through October) creates two categories of air cargo damage: first, physical damage from cargo handling disruptions during ground stop and terminal saturation events at Taoyuan Airport, where rushed loading and unloading under time pressure from typhoon approach windows increases the frequency of packing compression and impact damage; second, water ingress damage from inadequate weather protection during typhoon-adjacent ground handling periods.

**October Year 1** (4.6%) showed partial claim rate improvement as the immediate typhoon impacts cleared, but the October figure remained above the 4.5% threshold as residual claims from September shipments were processed.

**September Year 2** produced a recurrence at **5.1%** — slightly lower than Year 1 but still significantly above the high-risk marker. The modestly improved Year 2 result suggests that enhanced typhoon-season packing specifications implemented following Year 1's spike had a partial mitigating effect, though not sufficient to bring September claims within target range.

## Chart 2: Loss Ratio by Origin Country vs. Target

The combined bar and line chart presents actual loss ratios (colour-coded bars) against target loss ratios (dashed line with diamond markers) for each of the five origin countries.

**Taiwan** posts the highest actual loss ratio at **0.71** against a target of **0.62** — the most significant exceedance in the portfolio. The 0.09 loss ratio gap represents both the typhoon season claim spike captured in Chart 1 and a year-round elevated claim frequency driven by the density and fragility of Taiwan's primary export commodities: semiconductor wafers, LCD panels, and precision electronics components that require near-perfect packing to survive international air freight transit. When packing standards are inconsistent — particularly from smaller Taiwanese SME exporters who lack the packing engineering resources of larger firms — claim rates on Taiwan-origin cargo persistently exceed the portfolio average.

**SE Asia** at **0.60** (target 0.55) is the second-highest exceedance, driven by a combination of routing complexity (multiple transshipment points for cargo from Indonesia, Vietnam, and Thailand) and variable packing quality standards across the region's diverse supplier base.

**China** at **0.58** (target 0.55) is marginally above target, consistent with broadly sound packing standards from established Chinese electronics exporters but with persistent claim frequency from smaller exporters using inadequate cushioning for fragile goods.

**Korea** at **0.52** (target 0.50) is slightly above target, reflecting generally high packing quality from Korean electronics manufacturers but occasional claim activity from irregularly-shaped automotive electronics shipments.

**Japan** at **0.38** (target 0.42) is the only origin performing **below** its target — a distinctive result that reflects Japanese manufacturing's reputation for exceptional packing quality and the stable, typhoon-sheltered departure conditions at Narita and Kansai airports.

## Analytical Insights

The Taiwan loss ratio exceedance of 0.71 warrants a two-part response: targeted packing specification upgrades and an underwriting premium review. On packing specifications, Dimerco Canada's Taiwan freight advisory should specify minimum cushioning depths for semiconductor and LCD panel consignments, require individual product layer separation for stacked LCD glass, and mandate sealed waterproof poly-bags for all Taiwan-origin electronics during August-October shipments. These requirements should be communicated to Taiwan-origin shippers as part of Dimerco's standard annual typhoon-season advisory — ideally circulated in July so exporters have time to adjust packing materials procurement.

On underwriting, a Taiwan loss ratio of 0.71 against a target of 0.62 represents a 14.5% exceedance that is sustained across multiple years. At premium renewal, the underwriter will likely seek a rate adjustment of 10-15% on Taiwan-origin cargo — a conversation Dimerco Canada's insurance programme manager should enter with the claims analysis from this portfolio rather than negotiating from a position of ignorance about the precise loss ratio drivers.

Japan's below-target performance (0.38 vs. 0.42) offers a constructive counterpoint: the factors that make Japan-origin cargo low-risk — JIS packing standards, stable airport handling environments, and a mature damage-prevention culture among Japanese exporters — can be systematically promoted as best practices for other origins. A Japan-benchmarked packing standard guide, shared with Taiwan and SE Asia origin shippers through Dimerco's exporter communications, is a proactive quality improvement initiative that can reduce cross-origin claim rates over time.

## Skills Demonstrated

This project demonstrates knowledge of cargo insurance claim frequency analysis, origin-level loss ratio monitoring, typhoon season risk assessment, and the packing specification and underwriting response framework for managing weather-driven claims in a multi-origin Asia air freight portfolio. The dual-chart structure connecting monthly claim spikes to origin-level loss ratios provides the analytical depth used in insurance programme reviews and shipper risk advisory communications. Technical execution used Python with NumPy (seeded simulation, controlled typhoon event injection) and Matplotlib (annotated claim rate line chart, grouped bar/line chart for origin loss ratio comparison).

---
*CIFFA International Freight Forwarding Program — Coursework In Progress*
