# Sparse-View 3D Gaussian Splatting for In-Cabin Human Reconstruction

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

- PSNR
- SSIM
- LPIPS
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
