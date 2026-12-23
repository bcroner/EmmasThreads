# Open machines, version 0.1

**Status: plan and first sizing. No machine has been designed in full or built.** Until each one exists and passes its test, the tier buys a commercial machine.

## Order of work [proposed]

Easiest and safest first. Each machine reuses parts from the one before.

| Step | Machine | Replaces in the $10.0K tier | Ready when |
|---|---|---|---|
| 1 | **T-shirt press** | $630 press | Platen within ±5°C all over, 500 cycles, every fault test ends with heat off |
| 2 | **Pattern plotter and cloth cutter**, one layer | $290 cutter and hand cutting | A cut skirt is within 1 mm of its pattern |
| 3 | **Embroidery frame**: motion from step 2 under a bought sewing head | $4,000 embroidery machine | 100,000 stitches with no lost position |
| 4 | **Lockstitch head** | $999 Juki | 1 million stitches, holding tension from satin to denim |
| 5 | **Serger and coverstitch** | $1,148 | Same, on knits |
| 6 | **Studio robot**, with [Grab-a-Bot](https://github.com/bcroner/GrabABot) | Nothing yet | Changes 100 hoops with no person in reach |
| 7 | **Buildings**: studio, atelier, standard factory | Leased rooms | Stamped by a local architect or engineer |

The embroidery frame offers the biggest saving. The lockstitch head is the hardest, because its hook and needle must meet within hundredths of a millimetre at thousands of stitches a minute. Designs go in [BDECAD](https://github.com/bcroner/BDECAD) with STEP exports, a parts list and drawings.

## Step 1: T-shirt press, first sizing

From `hardware/press/press.py`:

| | |
|---|---|
| Platen | Aluminium, 16 × 20 × 0.75 in, 10.6 kg |
| Heat | 1,440 W, the most a 15 A circuit should carry for hours |
| Warm-up to 160°C | About 18 minutes |
| Clamp force at 10 / 20 / 40 kPa | 2.1 / 4.1 / 8.3 kN |

The frame should be designed for 10 kN until pressure film on a commercial press shows what a good print needs. That is about a ton of force: **the frame needs a stress check and a guard before anyone closes it.**

Required from the first prototype:

1. A thermal fuse and a separate over-temperature cutout, both independent of the software.
2. Earthed frame and platen, on a ground-fault protected circuit.
3. A press that opens by spring if power fails, and two-hand closing if it is ever motorized.
4. Automatic heat-off after 20 minutes without use.
5. Mains wiring checked by a qualified person. Selling presses needs testing by a recognized lab.

## License: one decision

The project license is the GNU AGPL, version 3 or later. It protects the code, drawings and CAD files. **It may not reach a physical machine built from them**, because copyright covers the drawing more clearly than the thing drawn. A company could possibly sell modified machines without sharing its changes.

The CERN Open Hardware Licence, strongly reciprocal version (CERN-OHL-S-2.0), was written for this gap. **[proposed]** Offer the `hardware/` folder under both licenses and keep the AGPL everywhere else. This is worth an hour with a lawyer.
