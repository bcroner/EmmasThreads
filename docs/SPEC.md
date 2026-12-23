# EmmasThreads specification, version 0.1

**Status: draft.** The $10.0K tier is worked out in [TIER-10K.md](TIER-10K.md). The other four are outlines.

Text marked **[proposed]** is a suggestion that needs the owner's yes or no.

## 1. Rules common to every tier

| Rule | Meaning |
|---|---|
| Upfront ceiling | The tier's price. Covers machines, tools and sales tax. |
| Monthly ceiling | One third of the upfront ceiling. Covers cloth and trim, power, software, upkeep and new equipment. |
| Demand unit **[proposed]** | One made-to-measure Extra Zipper skirt, 4.5 hands-on hours, so tiers can be compared. |
| Designer owns the brand **[proposed]** | The package sets up the designer's own label. No royalty and no required use of our brands. |
| One pattern format **[proposed]** | Parametric code in centimetres that outputs true-scale SVG, as in `patterns/draft.js`. A pattern written at $10.0K runs on a factory cutter. |
| Common robot interface **[proposed]** | The [Grab-a-Bot](https://github.com/bcroner/GrabABot) studio assistant takes the same work order in every tier. |

| Tier | Upfront | Monthly | People **[proposed]** | Skirts a month **[proposed]** |
|---|---|---|---|---|
| 1 | $10.0K | $3,333 | 1 | about 27 |
| 2 | $1.00M | $333,333 | 20 | about 530 |
| 3 | $100M | $33.3M | 2,000 | about 120,000 |
| 4 | $10.0B | $3.33B | set by the plan | millions |
| 5 | $1.00T | $333B | set by the plan | not limited by sewing |

Skirts a month is people × 160 hours × 75% on the machines ÷ hours per skirt. Hours per skirt are 4.5 in tiers 1 and 2, and an assumed 2.0 in tier 3, where cutting is automatic and each person repeats one operation.

## 2. What the three upper prices buy

**Working assumption: option A.** The owner is open on this, so it can still change.

This is the same question as section 2 of the SophiesBakeries specification, and both should get the same answer. For scale:

- PVH paid [$3 billion for Tommy Hilfiger in 2010](https://www.modaes.com/global/back-stage/pvh-from-mending-shirts-for-miners-to-building-an-empire-with-calvin-klein-and-tommy-hilfiger). **$10.0B is more than three times that.**
- Gucci's 2025 revenue was [about €6.0 billion](https://sg.linkedin.com/in/sv6501992). The $10.0B tier's monthly rule allows $40B **a year**.

| Option | Effect |
|---|---|
| **A. Program budget [proposed]** | The price funds many sites plus shared mills, training and machine development, with a separate cost per site. |
| B. One site per tier | Prices drop to real single-site costs and lose the 100x steps. |
| C. Spend it all on one site | Keeps the prices, but no known factory could absorb the money. |

The sections below assume A. The monthly rule should also say whether it covers **wages, rent and insurance**. From tier 2 up these are among the largest costs.

## 3. The tiers

### Tier 2: $1.00M, atelier
- **Purpose:** a full collection cut, sewn and fitted under one roof.
- **Machines:** single-ply automatic cutter, industrial lockstitch, overlock and coverstitch stations, buttonhole and bartack machines, multi-head embroidery, direct-to-garment printer, vacuum pressing tables, body scanner.
- **Rooms:** cutting, sewing, pressing, private fitting room, cloth store, small showroom.
- **Decide first:** own or lease the building, and whether 20 wages fit in the monthly ceiling.

### Tier 3: $100M, regional factories
- **Purpose:** designs from many tier 1 and 2 houses made in quantity near where they sell.
- **Site:** one standard factory plan with automatic spreading and cutting, sewing lines, finishing, a test lab and a made-to-measure line that runs single pieces.
- **Rules:** building and fire codes, two clear exits from every floor, wage law, and independent audits of any subcontractor.
- **Decide first:** cost per factory, first region.

### Tier 4: $10.0B, brand house
- **Purpose:** the scale of Tommy Hilfiger, Gucci, or Dolce & Gabbana, owned by its designer.
- **Parts:** design studios, flagship stores, own leather, shoe and accessory workshops, logistics, repair service, archive and school.
- **Decide first:** one house, or a group that funds many designers.

### Tier 5: $1.00T, fiber to fashion
- **Purpose:** the whole chain: farms and fiber plants, spinning, weaving, knitting, dyeing, factories, stores, and recycling worn cloth back into fiber.
- **Output:** the machines, cloth specifications and plans that the other four tiers use, all published.
- **Decide first:** which fibers, where, and the limit on water and dye discharge.

## 4. Extra Zipper

Beautiful clothes with superfluous zippers, so a date can reach in and enjoy the body underneath. **Adults only, in adult sizes.** The standard places are chest, biceps, abs, back, hips and ass, low front, and thighs.

Every extra zipper has five parts **[proposed]**:

| Part | Rule |
|---|---|
| **Length** | Half of the partner's hand measurement plus 4 cm, and never under 15 cm. A flat slit opens to twice its length, so this leaves 8 cm of ease. |
| **Locking slider** | An auto-lock slider, which [stays put until its tab is pulled](https://ykkamericas.com/difference-between-pin-lock-sliders-and-auto-lock-sliders/). |
| **Removable pull** | The tab comes off, so the wearer decides who can open it. **This part has to be designed and tested.** It must release by hand from inside if it jams. |
| **Reach-in lining** | Two overlapping flaps. A hand passes between them and the room sees only lining. Laws on public exposure and conduct vary by place and still apply to the wearer. |
| **Zip guard** | A soft strip behind the full length, with covered stops at both ends, so teeth never meet skin. |

Copy and pictures are sexy, never explicit, and always show clothes that the wearer chose to open.

## 5. Holidays Too

Dark wear for every holiday, old and new. It celebrates the part of us drawn to death, the dead and the villain, without shame.

| Holiday | Costume |
|---|---|
| Groundhog Day, February 2 | The Shadow |
| Valentine's Day, February 14 | Cardiac Arrest |
| Ides of March, March 15 | Twenty-Three |
| Tax Day, April 15 | The Collector |
| National Donut Day, first Friday in June | The Hole |
| [National Cheeseburger Day, September 18](https://nationaldaycalendar.com/celebrations/national-cheeseburger-day-september-18) | The Last Patty |
| Halloween, October 31 | The Host |
| The Longest Night, around December 21 | Midwinter |

Rules **[proposed]**: breakaway clasps at the neck, hems 5 cm clear of the floor, clear sight and hearing, no open flame. The dark jokes are about death, not about a real person's death. Children's costumes wait for a later version because more safety rules apply.

## 6. Made to measure

`patterns/draft.js` drafts a straight skirt with a hip zip and a hooded half-circle cloak. The sites and the studio use the same file. Tests check that the sewn waist and hip equal the body plus ease across the size range, that the zip fits the hand, and that the cloak pieces fit the cloth without overlapping. **No one has sewn these patterns yet.**

Body measurements are personal. They go to the maker and never into a public offer.

## 7. Orders through NOMGR

`tools/nomgr_offer.py` writes packages and commissions with the field names of NOMGR's `Voucher` and `Offer`, priced in whole milligrams of gold. At [$3,600.41 an ounce](https://usagold.com/daily-precious-metals-market-report-december-23-2026) on 2026-12-23, the $10.0K package is **86,389 mg** and one month is 28,797 mg.

A commission uses the maker's work slot as its unit id. NOMGR's own trade check then rejects the same slot sold twice, which `make nomgr` confirms.

Still missing in NOMGR: a way to load these offers from a file, codes for `interval_type`, and a private channel for measurements.

## 8. Selling clothes in the United States

This is a starting list, not legal advice.

- **Flammability:** clothing and costumes must meet [16 CFR part 1610](https://www.cpsc.gov/FAQ/Clothing). Plain-surface cloth of 2.6 oz per square yard or more is exempt from testing. Raised, fuzzy or very light cloth often is not.
- **Labels:** the FTC requires fiber content, country of origin, maker's identity and care instructions.
- **Children's products:** separate and stricter rules.

## 9. Names

Tommy Hilfiger, Gucci, Dolce & Gabbana and the machine brands are reference points. None of them is connected with this project.

## 10. Road to version 0.2

1. Confirm section 2 and settle the open items in TIER-10K.md.
2. Sew the skirt and the cloak in test cloth, on more than one body, and correct the drafts.
3. Build and test the removable pull.
4. Draft trousers and a jacket, which most of the Extra Zipper places need.
5. Flesh out the $1.00M tier.
