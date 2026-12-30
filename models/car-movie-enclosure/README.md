# Car movie player enclosure — generous-fit prototype

Native SolidCraft enclosure for a Raspberry Pi Zero W, mini-HDMI adapter, and an
all-in-one powered HDMI-to-composite cable converter. Requested with extra room
instead of waiting for exact converter measurements. **Not yet printed or physically fitted.**

![Assembled](previews/assembled.png)
![Exploded](previews/exploded.png)

## Design

- **160 × 110 × 50 mm** outside; nominal 154 × 104 × 44 mm cavity before bosses.
- One Base and one Lid; 3 mm walls/floor/lid, 5 mm exterior corner radii.
- Four screw-mounted Pi supports on the 58 × 23 mm mounting pattern.
- Open-top **40 × 19 mm common cable exit**: lay in cables before installing lid.
  Two USB power leads and yellow/red/white RCA leads emerge together. Braid/sleeve
  the external run, allowing the USB and RCA plugs to separate near their destinations.
- Adjustable converter and cable tie bridges; no brittle exact-size converter clips.
- Side and lid ventilation; mounting strap slots in both long walls.
- iHome AC charger remains **outside**, plugged into the vehicle outlet. No mains
  connections, charger dismantling, battery, or power distribution inside this case.
- SD access requires removing the lid. No external GPIO access is provided.

![Interior layout](previews/interior.png)
![Common cable exit](previews/cable-exit.png)

## Layout and dimensional confidence

Coordinates in mm, case lower corner at (0,0,0); common exit in x=0 wall.

| Reserved item | Origin | Size | Confidence |
| --- | --- | --- | --- |
| Pi PCB | 80,65,9 | 65 × 30 PCB | Official outline/mounting pattern |
| Pi clearance box | 80,65,9.1 | 65 × 30 × 16 | Provisional height, 0.1 above boss contact |
| Converter body space | 15,15,12 | 65 × 40 × 25 | Generous assumption, not measured |
| Adapter/connector space | 80,30,9 | 45 × 35 × 20 | Assumption, not exact connector model |

Pi holes: (83.5,68.5), (141.5,68.5), (83.5,91.5), (141.5,91.5).
Place GPIO toward y=95 and HDMI/USB toward the open interior. Maintain connector
and cable bend clearance; do not lever the rigid HDMI adapter against the PCB.
Use free floor space for broad cable loops. The converter's actual body, factory
lead lengths, molded strain reliefs and minimum bend radii have **not** been verified.
Extra case space is not proof that every factory cable length can be stored.

Reference: [official Zero W mechanical drawing](https://pip-assets.raspberrypi.com/categories/592-raspberry-pi-zero-w/documents/RP-008367-DS-1-raspberry-pi-zero-w-mechanical-drawing.pdf).
Converter context: [all-in-one cable listing](https://www.walmart.com/ip/16337850272).

## Hardware and assembly

- 4 × M3 × 12 mm pan-head lid screws. 3.4 mm lid clearance; 2.6 mm blind
  base pilots, 12 mm deep. About 9 mm engagement without washers.
- 4 × M2.5 × 6 mm pan-head Pi screws with insulating washers as needed.
  Standoffs have 2.1 mm blind pilots, 5.6 mm usable depth. With a nominal 1.6 mm
  PCB, engagement is about 4.4 mm before washers. Check real PCB thickness.
- Hand-tap the pilots to the screw thread before installing electronics. These
  are **plain printed pilots, not modeled threads or heat-set insert pockets**.
  Printed hole shrinkage varies; verify depth and diameter first. Do not force screws.
- Small cable ties fitting 5 × 3 mm threading windows; optional thin nonconductive
  silicone padding under converter and around cable ties.
- Soft edge trim/split silicone tubing at common exit; mounting straps up to about
  12 mm wide through 16 × 3 mm slots. Strap sizes and strength require a physical test.

1. Deburr and tap holes with all electronics removed; clean out every chip.
2. Screw Pi to its bosses, keeping hardware clear of components. Do not clamp PCB
   with the lid or allow converter weight to hang from the HDMI connector.
3. Secure converter with ties through bridges flanking its reserved space. Use
   nonconductive padding to keep it away from PCB/solder contacts. Preserve cooling.
4. Anchor cables individually to the two near-exit bridges (x=9), with enough slack
   to reach the higher exit without sharp bends. Gently snug ties, never crush jackets.
5. Add edge protection; lay five leads through the shared notch; install lid.
   No USB/RCA connector needs to pass through the notch. Ensure lid pinches no wire.
6. Sleeve/braid the external run. A braid alone is **not** strain relief.
7. Mount the case securely, ventilated and away from feet, seat rails, airbags,
   child-seat belts/anchors and moving seat parts. This is not a crash-rated mounting
   system; a loose box can become a projectile. Do not attach to child-seat hardware.

## Print setup (not sliced)

Print **Base ×1 and Lid ×1**, separately on a 180 × 180 mm or larger bed.
Both footprints are 160 × 110 mm; they do not fit side-by-side on an A1 mini.
Base prints floor-down, open side up. Lid prints flat. Exports preserve assembly
coordinates: the Lid starts at z=47; use the slicer's **drop to bed** for each part.
3MF files contain geometry, not a printer profile or machine commands.

Starting point: 0.4 mm nozzle, 0.20 mm layers, 4 walls, 5 top/bottom layers,
15–20% infill. Short tie windows and side slots require bridges; inspect the sliced
preview and bridge performance. No automatic support/printability claim is made.
PETG is preferable to PLA for this prototype; ABS/ASA may offer better hot-car
performance with a suitable enclosed-printer process. **No material here is
validated for parked-car heat.** Avoid direct sun; temperature-test the actual
assembly. Ventilation is not a thermal rating or electrical safety certification.

## Verification

- Fresh SolidCraft reopen: two closed positive-volume bodies, expected outer bounds.
- Rigid Base/Lid interference report: no overlap, unchecked pairs or exhausted budget.
- Reserved component-envelope check: no overlap; approximations only, no cable model.
- Independent binary-STL checks: one connected component per part, every edge has
  two incident triangles, consistent winding, positive signed volume, expected bounds.
  Checks do not prove absence of all possible triangle self-intersections.
- Assembled, exploded, interior and cable-exit CAD previews inspected.
- Reports and SHA-256 manifest are in `checks/`.

**Still required:** real converter/adapter fit, cable bend/storage and bundle diameter,
printed screw fit, connector access, electrical compatibility, RF, thermal soak,
strain relief, mounting strength, slicing and a physical print. Nothing has been
sent to a printer. Do not claim automotive qualification or safety certification.

## Editable source and reproduction

`source/assembled.sc` is the native editable assembly; `exploded.sc` is presentation
only. `assembled.json` is the saved native command timeline. Per-part STL, STEP and
3MF plus assembly STEP are in `exports/`.

Tested with SolidCraft CLI **0.30.0**. Python standard library only:

```sh
export SOLIDCRAFT_CLI=/path/to/solidcraft-cli
export SOLIDCRAFT_OUTPUT="$PWD/generated"
python3 source/build.py
python3 source/verify.py
```

These use an isolated headless MCP process scoped to the output directory, not the
open desktop document. Copy the named native files into `source/`, exports into
`exports/`, PNGs into `previews/`, and verification JSON into `checks/`; omit logs,
`tools.json`, and `.sc.bak` files. Then run `python3 source/check_mesh.py`.

Named parameters drive wall/floor/lid thickness, pilot diameters, standoff height
and exit dimensions. Outer layout, boss coordinates and gusset/pilot elevations
also contain fixed coordinates. **Not a fully resizable box**: edit the builder
and re-run all verification when changing layout or height. No exact-fit claim is
implied by the named parameter table.
