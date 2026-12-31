---
name: room-to-3d
description: Choose a workflow for room capture, furniture generation, Blender scene editing or local GLB review.
---

# Room to 3D

Ask which result is needed and what may leave the device. Default to keeping source photos, video, floor plans and location metadata private. Never publish raw captures as part of a demo.

| Goal | Tool | First check |
| --- | --- | --- |
| Explore a captured room | [Gaussian Splatting](https://github.com/graphdeco-inria/gaussian-splatting) | Inspect overlapping views, COLMAP poses and license conditions. A splat is a view representation, not a CAD solid. |
| Try a decor idea | [RoomGPT](https://github.com/Nutlope/roomGPT) | Obtain permission for the upload and check Bytescale and Replicate costs. Keep service keys out of commits. |
| Create a furniture asset | [TRELLIS](https://github.com/microsoft/TRELLIS) | Use an isolated subject on a suitable GPU. Check missing surfaces and scale against a measurement. |
| Assemble a scene | [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) | Keep the listener on loopback. Save a working copy and inspect the scene before changes. Review any code before execution. |
| Inspect the export | [model-viewer](https://modelviewer.dev/) | Export a self-contained GLB in meters. Check material appearance, dimensions and camera framing. |

## Example

Open a copy of the scene. List the objects and units first. Find the desk and report its width in meters. Ask me for the measured width before changing scale. Keep the original file and export a separate GLB.

## Polski

Najpierw ustal, czy celem jest wizualizacja, zmiana wystroju, model mebla czy edycja sceny. Zdjęcia, nagrania i plan pomieszczenia zachowaj lokalnie. Uzyskaj zgodę przed wysyłką plików do chmury. Pracuj na kopii i sprawdź jednostki oraz wymiary przed eksportem.

Przykład polecenia — otwórz kopię sceny i wypisz obiekty oraz jednostki. Znajdź biurko, podaj jego szerokość w metrach i zapytaj o rzeczywisty wymiar. Po sprawdzeniu skali wyeksportuj osobny GLB.
