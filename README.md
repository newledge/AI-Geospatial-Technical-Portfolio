# Yongzhe Zhang — AI Research and Engineering

[Research homepage](https://newledge.github.io/) · [Research videos](https://newledge.github.io/#videos) · [GitHub](https://github.com/newledge) · [Email](mailto:albertzhangyongzhe@gmail.com)

I've worked in algorithm development since 2014. I started with advertising, ranking and recommendation systems, then moved into computer vision and medical imaging. Since 2024, much of my work has been in remote sensing, GIS and language models for natural-resource applications. I also work on molecular modeling and robotic motion prediction.

This repository collects notes on selected projects and a few small Python examples.

## Remote sensing and GIS

- [Building extraction and change detection](02_Building_Extraction/Methodology.md) — aerial image segmentation, individual building footprints, multi-date image comparison, DSM-assisted analysis and GIS output. I have worked with U-Net and Siamese architectures, tiled inference and difficult-sample evaluation.
- [Tree canopy and settlement mapping](10_Tree_Canopy_And_Settlements/README.md) — high-resolution vegetation and settlement mapping. See also [individual tree-crown segmentation](10_Tree_Canopy_And_Settlements/Individual_Tree_Research.md), with particular attention to overlapping crowns and poorly defined boundaries.
- [Satellite embeddings for road and building mapping](03_Global_Geospatial_AI/README.md) — a local research pilot using satellite image embeddings and limited labeled data.
- [Land-use status monitoring](04_Land_Use_Monitoring/README.md) — parcel-level classification of idle, partly developed and developed land; global and local image features, label review and spatial analysis.
- [Agricultural remote sensing](06_Agricultural_Remote_Sensing/README.md) — crop recognition, semantic segmentation and model evaluation across different image resolutions.
- [Plant detection and counting](07_Tobacco_Plant_Recognition/README.md) — plant localization at different growth stages, spatial point generation and duplicate removal.
- [Terrain and object-height processing](08_Terrain_And_Object_Heights/README.md) — surface-height data processing and above-ground object filtering.
- [Scale robustness in aerial image segmentation](09_Scale_Robust_Segmentation/README.md) — experiments on training at different resolutions, batch normalization and inference stability.

[2026 geospatial engineering overview](docs/2026-geospatial-engineering.md)

## Language models and urban data

- [Natural-resource knowledge retrieval](11_Natural_Resources_RAG/README.md) — document processing, retrieval-augmented generation (RAG), domain fine-tuning and model distillation.
- [Multimodal AI engineering](12_Multimodal_AI_Engineering/README.md) — visual model adaptation, structured outputs and inference service development.
- [Urban data question answering](01_GenAI_Cities_Challenge/Architecture.md) — questions that require information from documents, tables, maps or other spatial datasets. I use a language model to interpret questions and select relevant evidence, while numerical and spatial calculations are performed by software.

### GenAI for Good: Cities Edition

I am participating in the challenge with Yongting Pan (GeoEvidence AI). We have proposed an assistant for maintaining Skopje's green infrastructure records, with document extraction, spatial matching and staff review of proposed updates. This is a project proposal, not a deployed municipal system. Competition-specific code and data are not included here.

## Python examples

These scripts use synthetic inputs, so they can be run without downloading datasets or model weights.

| Example | Description |
| --- | --- |
| [Mask evaluation](examples/README.md) | IoU, precision and recall with excluded pixels. |
| [Register validation](examples/evidence_register.py) | Source ID checks, planned and confirmed records, counts and areas. |
| [Temporal change audit](examples/temporal_change/README.md) | Gain, loss, net area and valid coverage from two aligned masks. |

From the repository root:

```bash
python3 examples/mask_evaluation.py
python3 examples/evidence_register.py
python3 examples/temporal_change/temporal_change_audit.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s examples/temporal_change -p 'test_*.py' -v
```

The temporal audit example has six synthetic cells, four of which can be compared. It reports 4 m² gained, 4 m² lost and zero net change. All five tests for this example passed locally.

## Medical imaging and molecular research

- [Hand radiograph analysis and bone-age estimation](13_Bone_Maturity_AI/README.md) — anatomical region detection and global/local image analysis.
- [Pediatric heart-sound analysis](14_Pediatric_Heart_Sound_AI/README.md) — acoustic features and abnormal heart-sound risk classification.
- [Molecular screening](05_Scientific_AI/README.md) — computational screening and assessment of molecular candidates.
- [Protein–ligand structure analysis and docking](15_Structure_Based_Molecular_Research/README.md) — binding-site analysis and structure-based screening.
- [Radiopharmaceutical chemistry informatics](16_Radiopharmaceutical_Chemistry_AI/README.md) — exploratory work on radiometal coordination chemistry and molecular property modeling.
- [Mass spectrometry and molecular identification](17_Mass_Spectrometry_Identification/README.md) — spectral analysis and local model evaluation.

These are computational studies; clinical performance and drug efficacy require separate validation.

## Computer vision, robotics and earlier work

- [Monocular vision and depth estimation](18_Monocular_Vision/README.md) — depth prediction and distance estimation from camera images.
- [Stereo vision and distance estimation](docs/stereo-ranging.md) — disparity, distance error and valid coverage across distance ranges.
- [Thermal imagery and depth boundaries](docs/thermal-depth.md) — testing when thermal contrast corresponds to a change in depth at night.
- [Robotic interception (OIPP)](docs/robotic-interception.md) — motion prediction and closed-loop control in simulation.
- [Road hazard prediction (PPR)](docs/road-hazard-replay.md) — an offline replay of vehicle positions, risk estimates and simulated evasive action.
- [Food image recognition](20_Food_Recognition/README.md) — fine-grained visual classification.
- [Prediction, ranking and recommendation](19_Predictive_And_Recommender_Systems/README.md) — earlier work on CTR prediction, FTRL, XGBoost, ALS and Spark/Hive data pipelines.

## Further notes

[Research topics](docs/research-capabilities.md) · [Evaluation methods](docs/evaluation-and-release.md)

Some projects were developed with colleagues as part of my professional work. The project pages describe my technical experience, not a release of institutional software or data. Internal metrics, unpublished inventions and restricted materials are excluded; the Python examples are standalone demonstrations.
