# Sparse-View 3D Gaussian Splatting for In-Cabin Human Reconstruction

<<<<<<< HEAD
Independent Research Project | Computer Vision & 3D Scene Understanding

## Overview

This project investigates sparse-view 3D human reconstruction
inside automotive cabins using 3D Gaussian Splatting (3DGS).

The main research direction is to investigate whether known
cabin geometry can improve reconstruction quality when only
a limited number of camera viewpoints are available.

## Research Questions

- How does the number of camera views affect reconstruction?
- Can known cabin geometry improve sparse-view reconstruction?
- What are the limitations of static 3D Gaussian Splatting
  for articulated human occupants?

## Dataset

Drive&Act:
https://www.driveandact.com/

The dataset provides multi-modal automotive cabin data,
including RGB, NIR, Depth, 3D body pose annotations,
and a model of the static vehicle interior.

Dataset usage is subject to the original license and
research-use conditions.

## Methodology

1. Dataset inspection and preparation.
2. Camera calibration and frame selection.
3. Baseline 3D Gaussian Splatting.
4. Sparse-view experiments.
5. Geometry-aware reconstruction experiments.
6. Quantitative evaluation.

## Evaluation
=======
**An Independent Research Project | Computer Vision & 3D Scene Understanding**

## 1. Overview

This project investigates sparse-view 3D human reconstruction inside automotive cabins using 3D Gaussian Splatting (3DGS).

The main motivation is to explore how known cabin geometry can help improve 3D scene reconstruction when only a limited number of fixed camera viewpoints are available.

The project is inspired by research challenges in automotive perception, particularly in-cabin occupant understanding, 3D scene representations, and Physical AI.

This is an independent research project and is not affiliated with Bosch.

## 2. Research Questions

The project aims to investigate the following questions:

- How does the number of camera viewpoints affect 3D reconstruction quality?
- Can known cabin geometry improve reconstruction under sparse-view conditions?
- How reliably can human occupants be represented using limited camera observations?
- What are the limitations of conventional 3D Gaussian Splatting in dynamic in-cabin environments?

## 3. Dataset

**Drive&Act: A Multi-Modal Dataset for Fine-Grained Driver Behavior Recognition in Autonomous Vehicles**

The project will investigate the Drive&Act dataset, which provides:

- Five calibrated camera viewpoints.
- RGB, Near-Infrared (NIR), and Depth modalities.
- 3D Body Pose and Head Pose annotations.
- A 3D model of the static vehicle interior.
- Long video sequences and hierarchical activity annotations.

Dataset website: https://www.driveandact.com/

Original publication:  
Martin et al., *Drive&Act: A Multi-Modal Dataset for Fine-Grained Driver Behavior Recognition in Autonomous Vehicles*, ICCV 2019.

**Important dataset consideration:** The available modalities differ across camera locations. The project will first examine camera calibration, synchronization, and modality compatibility before selecting suitable views for reconstruction.

The dataset is copyrighted by Fraunhofer IOSB and is provided for research use only. The original data will not be redistributed.

## 4. Proposed Methodology

### Stage 1: Dataset Analysis

- Examine the camera calibration parameters.
- Analyze available RGB, NIR, and Depth streams.
- Inspect the vehicle interior geometry.
- Identify suitable sequences with relatively static occupant poses.
- Examine available 3D body pose annotations.

### Stage 2: Scene Preparation

- Prepare the cabin geometry.
- Select suitable camera viewpoints.
- Extract synchronized frames.
- Organize camera intrinsics and extrinsics.
- Generate training and evaluation splits.

### Stage 3: 3D Reconstruction

Implement a baseline using 3D Gaussian Splatting.

Candidate frameworks:

- Nerfstudio / Splatfacto
- gsplat

### Stage 4: Sparse-View Experiments

Compare reconstruction quality using different numbers of training viewpoints:

- 3-view reconstruction
- 5-view reconstruction
- 10-view reconstruction, where suitable data is available
- Additional viewpoints for controlled synthetic experiments, if necessary

### Stage 5: Geometry-Aware Reconstruction

Investigate the use of known cabin geometry as a geometric prior.

Potential approaches include:

- Depth-based geometric constraints.
- Cabin-aware spatial constraints.
- Geometry-guided Gaussian initialization.
- Analysis of reconstruction consistency with cabin structure.

### Stage 6: Evaluation

Evaluate reconstruction quality using:
>>>>>>> d343b129775c58875f67ba9d631af88d2e565733

- PSNR
- SSIM
- LPIPS
<<<<<<< HEAD
- Depth RMSE (where valid ground truth is available)

## Technology Stack

- Python
- PyTorch
- Nerfstudio / Splatfacto
- gsplat
- OpenCV
- Blender

## Current Status

Research planning and initial project setup.

Implementation and experiments are planned.
No quantitative results are claimed at this stage.

## Disclaimer

This is an independent research project and is not
affiliated with Robert Bosch GmbH.
=======
- Depth RMSE, when valid ground-truth depth is available.

Compare both full-scene and human-region reconstruction quality.

## 5. Experimental Design

The main experiment will investigate the relationship between the number of available camera views and reconstruction quality.

A secondary experiment will investigate whether incorporating known cabin geometry improves sparse-view reconstruction.

All experiments will use clearly defined training and test viewpoints, consistent evaluation conditions, and documented configurations.

## 6. Technology Stack

- Python
- PyTorch
- 3D Gaussian Splatting
- Nerfstudio / gsplat
- OpenCV
- Blender
- NumPy
- COLMAP, where required

## 7. Expected Contributions

The expected outcomes include:

1. A reproducible sparse-view reconstruction pipeline.
2. An experimental comparison of reconstruction quality under different camera configurations.
3. An investigation of cabin geometry as a prior for 3D reconstruction.
4. An analysis of the limitations of static Gaussian representations for articulated human occupants.
5. A foundation for future research on dynamic 3D scene representations for automotive perception.

## 8. Current Status

**Status: Research planning and dataset investigation.**

The research questions, proposed methodology, and experimental design have been outlined.

Implementation, experiments, and quantitative evaluation are planned as subsequent stages.

Results will be added as experiments are completed.

## 9. References

Martin, M., Roitberg, A., Haurilet, M., Horne, M., Reiß, S., Voit, M., & Stiefelhagen, R. (2019).

*Drive&Act: A Multi-Modal Dataset for Fine-Grained Driver Behavior Recognition in Autonomous Vehicles.*

ICCV 2019.

Dataset: https://www.driveandact.com/

Nerfstudio: https://docs.nerf.studio/

gsplat: https://github.com/nerfstudio-project/gsplat

---

**Note:** This is an independent exploratory research project. The proposed experiments and contributions are research objectives, not completed or experimentally validated results.
>>>>>>> d343b129775c58875f67ba9d631af88d2e565733
