# Sparse-View 3D Gaussian Splatting for In-Cabin Human Reconstruction

<p align="center">
  <b>3D Computer Vision | Neural Scene Representations | Automotive AI</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Research-Independent%20Project-blue">
  <img src="https://img.shields.io/badge/Status-Ongoing-orange">
  <img src="https://img.shields.io/badge/Python-3.10-blue">
  <img src="https://img.shields.io/badge/Framework-Nerfstudio-green">
  <img src="https://img.shields.io/badge/Method-3D%20Gaussian%20Splatting-purple">
</p>

---

## 1. Overview

This project investigates **sparse-view 3D human reconstruction inside automotive cabins using 3D Gaussian Splatting (3DGS)**.

The central research question is whether known vehicle cabin geometry can serve as a useful geometric prior to improve 3D reconstruction when only a limited number of fixed camera viewpoints are available.

Unlike conventional outdoor reconstruction scenarios, an automotive cabin provides a relatively constrained environment with known structural geometry, fixed camera locations, and occupants whose poses and movements introduce significant reconstruction challenges.

This project explores the potential of combining:

- Sparse multi-view observations.
- Neural 3D scene representations.
- Known vehicle cabin geometry.
- Depth information and human pose annotations.
- Quantitative reconstruction evaluation.

The research is motivated by challenges in automotive perception, occupant monitoring, 3D scene understanding, and Physical AI.

**Project type:** Independent research project.

**Affiliation:** This project is not affiliated with or endorsed by Robert Bosch GmbH.

---

## 2. Research Motivation

Modern automotive perception systems increasingly need to understand not only the external driving environment but also the vehicle interior.

In-cabin perception involves several challenges:

- Limited camera viewpoints due to practical installation constraints.
- Occlusion between occupants and vehicle components.
- Complex articulated human poses.
- Limited observations of certain body regions.
- The need for reliable 3D representations from a small number of cameras.

3D Gaussian Splatting provides an efficient approach to representing and rendering 3D scenes.

However, standard Gaussian Splatting does not automatically exploit the known geometric structure of a vehicle cabin.

This motivates an investigation into geometry-aware reconstruction under sparse-view conditions.

---

## 3. Research Questions

The project focuses on four primary research questions:

**RQ1 — Sparse-View Reconstruction**

How does the number of available camera viewpoints affect the quality of 3D reconstruction inside an automotive cabin?

**RQ2 — Cabin Geometry Prior**

Can known vehicle cabin geometry improve reconstruction quality and geometric consistency under sparse-view conditions?

**RQ3 — Human Reconstruction**

How reliably can an occupant's visible geometry be reconstructed using a limited number of fixed camera observations?

**RQ4 — Dynamic Scene Limitations**

What are the limitations of conventional static 3D Gaussian Splatting when applied to articulated and moving human occupants?

---

## 4. Dataset

### 4.1 Drive&Act

The primary real-world dataset considered in this research is:

**Drive&Act: A Multi-Modal Dataset for Fine-Grained Driver Behavior Recognition in Autonomous Vehicles.**

Official website:

https://www.driveandact.com/

Original publication:

Martin et al., ICCV 2019.

The dataset provides:

- Approximately 12 hours of video data.
- 29 long video sequences.
- A calibrated multi-view camera system with five viewpoints.
- RGB, Near-Infrared (NIR), and Depth modalities.
- Markerless 3D body pose and head pose annotations.
- A model of the static vehicle interior.
- Hierarchical driver activity annotations.

### 4.2 Available Camera Modalities

The camera modalities are not identical across all viewpoints.

| Camera location | Available modalities |
|---|---|
| Center mirror | NIR |
| A-Column co-driver | RGB, Depth, NIR, Kinect IR |
| A-Column driver | NIR |
| Ceiling | NIR |
| Steering wheel | NIR |

This distinction is important for experimental design.

The initial RGB reconstruction experiments will focus on compatible RGB observations. Multi-modal and cross-view investigations will be treated separately.

### 4.3 Planned Dataset Usage

The following resources are planned for investigation:

| Resource | Purpose |
|---|---|
| Kinect Color | RGB observations |
| Kinect Depth | Depth analysis and geometric evaluation |
| ICCV Interior | Static cabin geometry |
| ICCV OpenPose 3D | Human pose analysis |

Dataset download page:

https://www.driveandact.com/

**Dataset restrictions:** The original dataset is copyrighted by Fraunhofer IOSB and is provided for research use only. Raw videos, annotations, and other restricted dataset files will not be redistributed through this repository.

### 4.4 Dataset Preparation

The planned preprocessing pipeline includes:

1. Inspecting the available video sequences.
2. Identifying suitable frames and relatively stable occupant poses.
3. Extracting RGB and Depth frames.
4. Examining synchronization and camera calibration information.
5. Inspecting the cabin geometry and 3D pose annotations.
6. Preparing reproducible training and evaluation splits.

The availability and compatibility of the required calibration and synchronization information will be verified before multi-view reconstruction experiments.

---

## 5. Proposed Methodology

The research is organized into two complementary experimental tracks.

### Track A — Real-World Dataset Investigation

This track investigates the available Drive&Act data.

Main objectives:

- Analyze the available camera modalities.
- Examine RGB and Depth observations.
- Investigate the relationship between human pose and cabin geometry.
- Assess the feasibility and limitations of real-world sparse-view reconstruction.

### Track B — Controlled Synthetic Experiments

A synthetic automotive cabin scene will be created using Blender.

The scene will contain:

- A 3D vehicle interior.
- A seated human model.
- Known camera positions and orientations.
- Controlled camera intrinsics and extrinsics.
- RGB renders.
- Depth maps.
- Human segmentation masks.
- Ground-truth scene geometry.

This track will provide controlled conditions for comparing different numbers of camera viewpoints.

The planned camera configurations include:

- 3 training views.
- 5 training views.
- 10 training views.
- 20 training views.

The synthetic experiment will use held-out camera viewpoints for evaluation.

The number of views will refer to training observations, not the total number of rendered images.

---

## 6. 3D Reconstruction Pipeline

The baseline reconstruction framework will be based on 3D Gaussian Splatting.

Candidate implementations:

- Nerfstudio / Splatfacto
- gsplat

The planned workflow is:

1. Prepare calibrated camera parameters.
2. Organize input images and camera poses.
3. Generate the required dataset configuration.
4. Train the baseline Gaussian Splatting model.
5. Render novel viewpoints.
6. Evaluate reconstruction quality.
7. Compare results across camera configurations.

### 6.1 Baseline Reconstruction

The initial baseline will use conventional 3D Gaussian Splatting without additional cabin-specific geometric constraints.

This will establish a reference for subsequent experiments.

### 6.2 Geometry-Aware Reconstruction

The second stage will investigate the use of known cabin geometry as a geometric prior.

Potential approaches include:

- Depth-based geometric supervision.
- Spatial constraints based on cabin geometry.
- Geometry-guided Gaussian initialization.
- Geometric consistency analysis.

The specific implementation will be selected after evaluating the baseline and available geometric information.

### 6.3 Dynamic Scene Considerations

A moving occupant violates the static-scene assumption of conventional 3D Gaussian Splatting.

The initial experiments will therefore focus on relatively stable occupant poses and temporally consistent observations.

Dynamic Gaussian representations and articulated human reconstruction will be considered as possible extensions.

---

## 7. Experimental Design

The project will investigate the following experiments.

| Experiment | Description | Status |
|---|---|---|
| E01 | Drive&Act dataset inspection | Planned |
| E02 | Synthetic cabin scene generation | Planned |
| E03 | 3-view Gaussian reconstruction | Planned |
| E04 | 5-view Gaussian reconstruction | Planned |
| E05 | 10-view Gaussian reconstruction | Planned |
| E06 | 20-view Gaussian reconstruction | Planned |
| E07 | Geometry-aware reconstruction | Planned |
| E08 | Quantitative evaluation | Planned |

All quantitative comparisons will use clearly documented training and test splits.

For fair comparisons, image resolution, scene configuration, evaluation viewpoints, and training settings will be controlled wherever possible.

---

## 8. Evaluation Metrics

The reconstruction pipeline will be evaluated using:

| Metric | Purpose |
|---|---|
| PSNR | Image reconstruction fidelity |
| SSIM | Structural similarity |
| LPIPS | Perceptual image similarity |
| Depth RMSE | Depth reconstruction accuracy |

Evaluation will consider both:

- Full-scene reconstruction quality.
- Human-region reconstruction quality.

Depth RMSE will only be reported where valid and appropriately aligned ground-truth depth is available.

No experimental performance values are claimed at the current stage.

---

## 9. Technology Stack

The planned technology stack includes:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PyTorch | Deep learning framework |
| CUDA | GPU acceleration |
| Nerfstudio | Neural scene reconstruction |
| Splatfacto | Gaussian Splatting baseline |
| gsplat | Gaussian Splatting implementation |
| OpenCV | Image and video processing |
| Open3D | 3D geometry processing |
| Blender | Synthetic scene generation |
| NumPy / SciPy | Numerical computation |
| Matplotlib | Visualization and analysis |
| LPIPS / scikit-image | Evaluation |

---

## 10. Repository Structure

```text
bosch-cabin-3dgs/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── configs/
│   ├── cameras.json
│   └── experiment.yaml
│
├── data/
│   ├── raw/
│   │   └── drive_and_act/
│   ├── processed/
│   │   ├── images/
│   │   ├── depth/
│   │   ├── masks/
│   │   └── poses/
│   └── synthetic/
│
├── scripts/
│   ├── inspect_dataset.py
│   ├── extract_frames.py
│   ├── render_dataset.py
│   ├── prepare_nerfstudio.py
│   ├── train_3views.sh
│   ├── train_5views.sh
│   └── evaluate.py
│
├── src/
│   ├── dataset/
│   ├── geometry/
│   ├── reconstruction/
│   └── evaluation/
│
├── results/
│   ├── reconstruction/
│   ├── comparison/
│   └── metrics.csv
│
├── figures/
│
└── docs/
    ├── dataset_notes.md
    ├── experiment_protocol.md
    └── limitations.md
```

---

## 11. Installation

The development environment is planned around Python 3.10 and a compatible NVIDIA CUDA-enabled GPU.

### Step 1 — Create Conda Environment

```bash
conda create -n cabin3dgs python=3.10 -y
conda activate cabin3dgs
```

### Step 2 — Install PyTorch

Install a PyTorch version compatible with the installed NVIDIA driver and the selected CUDA build.

Refer to:

https://pytorch.org/get-started/locally/

### Step 3 — Install Nerfstudio

Follow the official installation instructions:

https://docs.nerf.studio/

### Step 4 — Install Project Dependencies

```bash
pip install -r requirements.txt
```

Exact package versions and environment specifications will be documented after installation and compatibility testing.

---

## 12. Reproducibility

To support reproducible research, the following information will be documented for each experiment:

- Dataset sequence and frame selection.
- Camera calibration parameters.
- Training and test viewpoints.
- Image resolution.
- Model configuration.
- Training iterations.
- GPU and software environment.
- Evaluation metrics.
- Random seeds, where applicable.

Experiment configurations will be stored under `configs/`.

Results and evaluation summaries will be stored under `results/`.

---

## 13. Limitations

The project recognizes several important limitations:

1. Drive&Act does not provide RGB observations from all five camera viewpoints.
2. Cross-modal reconstruction requires careful treatment of sensor differences.
3. Standard Gaussian Splatting assumes a static scene.
4. Human articulation and occlusion can make sparse-view reconstruction difficult.
5. The quality of geometry-aware supervision depends on the accuracy and coordinate alignment of the cabin model and camera parameters.
6. Synthetic experiments may not fully represent real-world sensor noise, illumination, and material properties.

These limitations will be considered when interpreting experimental results.

---

## 14. Expected Research Outcomes

The expected outcomes of this investigation are:

1. A reproducible pipeline for sparse-view 3D reconstruction in automotive cabin environments.
2. A controlled comparison of Gaussian Splatting reconstruction under different camera configurations.
3. An investigation of known cabin geometry as a prior for sparse-view reconstruction.
4. Quantitative and qualitative analysis of human-region reconstruction.
5. An assessment of the limitations of static 3D representations for dynamic in-cabin perception.

These are research objectives and will be updated as experimental evidence becomes available.

---

## 15. Project Roadmap

- [ ] Initial repository setup.
- [ ] Development environment configuration.
- [ ] Drive&Act dataset inspection.
- [ ] Camera calibration and synchronization analysis.
- [ ] Synthetic cabin scene creation.
- [ ] RGB and Depth dataset preparation.
- [ ] Baseline 3D Gaussian Splatting.
- [ ] Sparse-view experiments.
- [ ] Geometry-aware reconstruction.
- [ ] Quantitative evaluation.
- [ ] Research report and visualization.

---

## 16. References

**Drive&Act**

Martin, M., Roitberg, A., Haurilet, M., Horne, M., Reiß, S., Voit, M., and Stiefelhagen, R.

*Drive&Act: A Multi-Modal Dataset for Fine-Grained Driver Behavior Recognition in Autonomous Vehicles.*

ICCV 2019.

Dataset: https://www.driveandact.com/

**3D Gaussian Splatting**

Kerbl, B., Kopanas, G., Leimkühler, T., and Drettakis, G.

*3D Gaussian Splatting for Real-Time Radiance Field Rendering.*

ACM Transactions on Graphics, 2023.

Paper: https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/

**Nerfstudio**

https://docs.nerf.studio/

**gsplat**

https://github.com/nerfstudio-project/gsplat

---

## 17. Current Project Status

**Current stage: Initial research planning and repository setup.**

The research motivation, primary questions, dataset selection, proposed methodology, and experimental roadmap have been defined.

The implementation and quantitative evaluation stages are planned next.

This repository will be updated progressively as the research and experiments develop.

---

*Independent research project exploring neural 3D scene representations and sparse-view automotive perception.*