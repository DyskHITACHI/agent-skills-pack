---
name: scan-to-cad
description: Plan a measured reconstruction in Autodesk Fusion or Blender, inspect a mesh and locate reusable models and PBR textures.
---

# Scan to CAD

Ask whether the deliverable is an editable component, printable mesh or textured visualization. Confirm the software version and available tools. Keep scans and location data local unless the user approves sharing.

1. Record units, reference span, independent check span, tolerances and mating surfaces. Ask for missing orthogonal views. Mark hidden geometry unknown. Never infer precision from a photo alone.
2. For mechanical parts in Fusion, calibrate a canvas or insert a mesh. Rebuild dimensioned profiles and hole centers as features where conversion would preserve noise. Keep the native project, export STEP and verify two dimensions after reopening.
3. For organic parts in Blender, duplicate the mesh, verify scale, inspect normals and run 3D Print Toolbox. Inspect open boundaries before closing them. Recheck volume, wall thickness and intentional openings after repairs. Verify exported STL dimensions in a slicer.
4. For parts search by manufacturer identifier and dimensions in 3Dfindit. For visuals search Blendkit or Poly Haven. Record the source URL, author, license, permitted redistribution and cost per asset. If browsing is unavailable provide search phrases only.
5. For PBR use sRGB base color, non-color roughness and normal data, and a Normal Map node. Check UV scale. Reopen GLB for visual inspection. A texture alone adds no physical relief to STL.
6. Report files actually generated, checks actually run and remaining uncertainties. Never claim an export from a tool you cannot access.

Interactive EN/PL companion in the [Kobra dashboard](https://github.com/DyskHITACHI/kobra-s1-toolkit#scan-to-cad-with-ai).
