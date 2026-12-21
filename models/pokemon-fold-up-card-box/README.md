# Thin fold-up card box — V5

![Native CAD preview in ABS test colors](previews/assembled-test-colors.png)

Print flat, then fold into a thin box and secure seven integral snaps. Intended for a small stack of sleeved Pokémon-sized cards, roughly 5–10; actual sleeve thickness varies.

## Validated status
- V5 successfully printed and assembled in ABS, confirmed by the owner on December 21, 2026. This is an initial assembly result, not fatigue/lifetime testing.
- Earlier V4 broke at the end-root fold beside the orange artwork. V5 pulls that artwork edge back 3.5 mm, increasing the structural-color border from 1 to 4.5 mm. Other geometry is unchanged. The successful test does not prove the exact failure mechanism.
- Native closed-solid, final-state interference and exported-mesh checks passed. No CAD check proves physical strength or folding reliability.
- A1 mini PLA version has been sliced and queued for its first test; physical fold durability remains unverified.

## Dimensions
- Main folded envelope: 68.7 × 94.2 × 8.5 mm; end overlaps increase maximum depth to 9.3 mm.
- Panels: 0.6 mm; fold strips: 0.2 mm.
- Heads: 3.7 × 1.7 × 0.2 mm; stems: 3 × 1.2 mm; receiving holes: 3.5 × 1.5 mm, rotated where appropriate.
- Nominal limiting stack clearance: 5.7 mm. A 66 × 91 × 5.5 mm CAD reference has 0.1 mm minimum clearance.
- Three studs behind the graphic face engage an internal seam flap. Two fasteners close each end. Corners meet with relief; they are not extra snap joints.

## Files
- `source/fold-v5-flat.sc`: editable native SolidCraft flat design.
- `source/fold-v5-folded.sc`: separate analytic folded reference, NOT a printable solid assembly.
- `source/build_v5.py` and `cad_rpc.py`: rebuild with SolidCraft CLI 0.30.0 and Python3. Set `SOLIDCRAFT_CLI` if not on PATH; optional `SOLIDCRAFT_OUTPUT`. Run `python3 source/build_v5.py`. Recorded parameters are not all linked to feature expressions; do not assume global resizing is automatic.
- `exports/Pokemon-fold-up-v5-AMS.3mf`: multipart source with fixed relative placement. Contains the tested P2S ABS profile and cyan/orange/magenta test colors. Change printer/profile and placement before using another machine; not a universal ready-to-print file.
- Individual STLs are registered material regions. Import together as one multipart object; never auto-arrange them independently. Coordinates retain original plate placement.
- STEP exports include printable net and separate folded reference.

## Material regions
Logical1: NetCore, BottomColor, ButtonColor → white (tested cyan).
Logical2: TopColor → red (tested orange).
Logical3: BandColor → black (tested magenta).

## Tested P2S settings
0.4mm nozzle,0.2mm layers,2walls/Arachne,4top/bottom layers,no supports,no brim,prime tower,GenericABS. First layer25mm/s,infill35mm/s; outer walls60,inner90; elephant-foot compensation0.1mm. Estimated48m37s and10.90g with3colors; observed about53minutes including preparation. Do not use ABS temperatures for PLA.

## Assembly and caution
Let the plate release safely; support panels when removing the very thin net. Graphic stays outside. Gently bend rounded corners rather than sharply crease. Fasten the internal long seam, then bottom, insert cards, close top. Stop if a fold cracks or a snap requires force. Repeated opening durability is unverified; do not assume injection-molded living-hinge life. No sharp-corner sealing/waterproofing claim.

Attribution and licensing status: [RIGHTS.md](../../RIGHTS.md).

## A1 mini / PLA project
`exports/Pokemon-fold-up-v5-A1mini-source.3mf` is a separate source project with resolved A1 mini0.4mm/PLA profiles, white/red/black logical material regions and a180×180mm layout. Model and prime-tower extrusion bounds checked within the bed. Re-slice and verify your actual spool assignments. The P2S ABS project must not be sent directly to an A1 mini.

A1 slice estimate:50m26s,about14.3g,9layers,220°C nozzle/65°C textured plate. Bambu PLA Basic for white, Generic PLA for red and black. These are test settings, not a claim that the ABS fold performance transfers to PLA. No pre-sliced G-code or printer connection information is committed.
