# The $10.0K studio, version 0.1

One designer, one room, two ordinary household circuits. It makes fitted skirts, cloaks, printed T-shirts and embroidery under the designer's own label.

| | |
|---|---|
| Upfront, prices found 2026-12-23, with 8% tax | **$9,936.94**: $63.06 under the ceiling |
| Upfront at regular prices | $10,206.94: **$206.94 over** |
| Monthly ceiling | $3,333.33 |
| Sample month's cost | $1,889, leaving $1,444 for new equipment. **The designer's pay is not included.** |
| Power | Two separate 120 V, 15 A circuits. **One is not enough.** |

All totals come from [`data/tier-10k.json`](../data/tier-10k.json). Change a number there, then run `python3 tools/tier.py`.

## 1. Equipment

| Item | Regular | Found | Does |
|---|---|---|---|
| [Juki DDL-8700](https://www.walmart.com/c/kp/juki-ddl), table and servo motor | $999.00 | $999.00 | Straight seams, zippers |
| Juki MO-654DE serger | [$549.00](https://www.qualitysewing.com/products/juki-mo-654de-portable-2-3-4-thread-serger) | [$499.00](https://www.target.com/p/juki-mo-654de-pearl-2-3-4-thread-serger-sewing-machine/-/A-89134215) | Seam edges, knits |
| Janome CoverPro 1000CPX | [$749.00](https://janome.com/?p=3821) | [$649.00](https://www.qualitysewing.com/products/janome-coverpro-1000cpx-coverstitch-machine) | Stretch hems |
| Janome HD3000 | [$529.00](https://www.qualitysewing.com/products/janome-hd3000-heavy-duty-sewing-machine) | [$469.00](https://www.target.com/p/-/A-89051552) | Zigzag, buttonholes |
| [Brother PRS100](https://www.brother-usa.com/products/prs100) | $3,999.99 | $3,999.99 | Embroidery up to 8 × 8 in, on a free arm |
| [HPN Black Series 16 × 20 in](https://www.walmart.com/ip/7235756074) | $629.95 | $629.95 | T-shirt press |
| [Silhouette Cameo 5](https://www.silhouetteamerica.com/cameo-5?c=b) | $329.99 | $289.99 | Vinyl and stencils |
| [Singer DF150 dress form](https://www.staples.com/singer-adjustable-dress-form-flannel-df150sm-rd/product_24702077) | $209.99 | $209.99 | Women's fitting, S/M |
| [Male torso form](https://www.ebay.com/itm/397331008477) | $174.95 | $174.95 | Men's fitting, padded to measure |
| Grab-a-Bot studio assistant, level 0 | $0 | $0 | See section 5 |
| Tools and supplies, 17 lines | $1,280.00 | $1,280.00 | Allowances, not quotes |
| Sales tax, 8% assumed | $756.07 | $736.07 | |
| **Total** | **$10,206.94** | **$9,936.94** | |

"Found" is a price seen in a web search, not a cart total. Some pages are months old. Delivery, cloth stock, business registration and insurance are not included.

**The embroidery machine takes 40% of the money.** A [Brother PE900](https://www.brother-usa.com/p/embroidery/PE900), [seen at $1,079.99](https://www.target.com/s/brother+pe900), would free about $3,150 with tax. It has a 5 × 7 in field and no free arm, so finished sleeves and trouser legs are harder to embroider. A [10-needle Ricoma EM-1010 at $5,079](https://info.ricoma.com/embroidery/contact-us/em-1010) puts the total about $1,100 over.

## 2. Room and power

About 10 × 12 ft: machines along one wall, the 36 × 72 in table in the middle, press and iron on their own circuit.

| Circuit | Runs | Rule |
|---|---|---|
| **H, heat** | T-shirt press, iron | **One at a time, always** |
| **U, utility** | Sewing machines, embroidery, cutter, lights | Highest load in the plan: 870 W |

A 15 A circuit supplies 1,800 W at most. Wattages are assumptions, so check each nameplate. No extension cords or power strips on circuit H.

## 3. What a month makes

These hours and costs are assumptions to time in the studio.

| Piece | Hours | Materials | Made | Floor price |
|---|---|---|---|---|
| Extra Zipper skirt, made to measure | 4.5 | $38 | 12 | **$169** |
| Holidays Too hooded cloak | 6.0 | $72 | 8 | **$246** |
| Printed or embroidered T-shirt | 0.5 | $9 | 40 | **$24** |

That is 122 of 160 hours. The rest goes to fittings, design, photos and orders. The floor price pays for materials, overhead and the maker at $25 an hour. **It includes no profit, rent, selling fees or income tax.**

## 4. Monthly budget

| | |
|---|---|
| Cloth, trim and thread | $1,392 |
| Flammability and wear testing (allowance) | $150 |
| Replacement reserve | $112 |
| Needles, blades, stabilizer, transfer film (allowance) | $90 |
| Maintenance and repairs (allowance) | $80 |
| Design and digitizing software (allowance) | $40 |
| Electricity, 137 kWh at 18.2¢ | $25 |
| **Left for new equipment and the bot** | **$1,444** |

## 5. Studio assistant

**There is no robot to buy yet.** GrabABot has a control loop and a safety layer, but nothing for sewing.

| Level | Does | Pays for it |
|---|---|---|
| **0, at launch** | Work-order checklist and a rule card: one heater at a time on circuit H | $0 |
| **1** | Cameras and sensors: thread breaks, low bobbin, stitch faults, a press left hot | About 1 month of the bot fund |
| **2** | One arm that changes hoops, loads the press and moves cut pieces, behind a guard | About 7 months, if it costs $10,000 |
| **3** | Feeds cloth through a sewing machine | Research. Limp cloth is hard for robots |

At every level, a hard-wired stop button cuts heat and motion, and losing a sensor means heat off.

## 6. Safety

1. **Fire:** never leave the press or iron on in an empty room. Keep cloth and foam 3 ft from them. Extinguisher by the door.
2. **Hands:** foot off the pedal and motor off before threading. Use the needle guard.
3. **Air:** open a window when pressing transfers or cutting coated cloth.
4. **Fittings:** ask before touching a client, say where and why, and offer a second person in the room. This matters most for Extra Zipper.

## 7. Version 0.1 is accepted when

- [ ] A live cart, delivered and with real tax, is at or under $10,000.
- [ ] The two circuits are proved separate and hold both sample days.
- [ ] One skirt, one cloak and one T-shirt are made, timed and worn.
- [ ] The skirt fits its wearer, and the zip fits their partner's hand.
- [ ] One month of receipts is at or under $3,333.

## 8. Questions for the owner

1. **Is $10,000 before or after tax?** SophiesBakeries needs the same answer.
2. **Keep the $4,000 embroidery machine,** or take the smaller one and put $3,150 into the bot?
3. **Does the monthly third pay the designer?** After the sample month $1,444 is left, or about $9 an hour.
