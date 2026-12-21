# Godzilla R6 Heavy Walk

A looping, 2-second **Roblox KeyframeSequence** for a standard R6 character rig. This is animation data only; it does not create a Godzilla model or custom rig.

## Files

- `Godzilla_R6_Heavy_Walk.rbxmx` — XML Roblox model source containing a named `KeyframeSequence` (included in this repository).
- `Godzilla_R6_Heavy_Walk.rbxm` — native binary Roblox model containing the same sequence (the ready-to-import binary is provided separately with this delivery).
- `build_animation.py` — reproducible generator for the sequence and its pose data.

## Animation

- Loop: enabled; duration: 2.0 seconds
- Priority: Movement
- Nine keyframes, every 0.25 seconds, with the final keyframe named `End`
- R6 joint pose hierarchy: `HumanoidRootPart > Torso > Head / Left Arm / Right Arm / Left Leg / Right Leg`
- Heavy alternating leg swing, counter-swinging arms, slight forward torso pitch and weight-shift/head motion

## Import in Roblox Studio

Roblox Creator Hub's import workflow is: select an R6 rig, select its `AnimSaves` folder in Explorer, right-click and choose **Insert From File**, then load the imported sequence in Animation Editor using **⋯ > Load**. If the rig has no `AnimSaves`, create and save a new animation first. Official instructions: https://create.roblox.com/docs/en-us/education/build-it-play-it-island-of-move/sharing-animations

The animation is a local KeyframeSequence; it has **not** been uploaded/published as an animation asset and has no asset ID. Roblox Studio playback and Studio Lite/mobile import were not available for verification here.

## Validation

The `.rbxm` was produced with Roblox's rbx-dom binary serializer and converted back to XML. The round-trip check confirmed the sequence class, loop flag, Movement priority, all nine keyframe times (0.00–2.00), all expected R6 pose names, and finite CFrame values.
