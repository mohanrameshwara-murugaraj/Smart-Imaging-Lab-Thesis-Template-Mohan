# Figure provenance and remediation register

Audit date: 2026-12-10.

This register records evidence available in active thesis sources and repository files. A viewed image does not independently validate its underlying dataset or checkpoint. No experimental plots were regenerated or deleted.

| Asset | Category | Evidence / scope | Verification and open requirements |
|---|---|---|---|
| mri_quality_comparison.png | MRI panels | Original MRI display; dynamics 0,14,15 at slice 18 visible | PNG viewed; subject and display parameters require source record |
| fetal_dmri_signal_loss.png | MRI panels | Paired Good/Artifact parent dynamics; shared grayscale per caption | PNG viewed; source IDs and scaling not independently checked |
| research_workflow.pdf | Conceptual | Existing methodology overview | PDF bytes accessible; visual review pending |
| pipeline_3d.svg / pipeline_3d.pdf | Conceptual | Volumetric segmentation and intensity crop | Source inspected; final render pending |
| pipeline_2d.svg / pipeline_2d.pdf | Conceptual | Successful slice processing path | Source inspected; final render pending |
| mobilenetv3_unet_architecture.svg / mobilenetv3_unet_architecture.pdf | Conceptual | Five encoder scales, four decoder stages | Source inspected; final render pending |
| single_slice_segmentation_workflow.svg / single_slice_segmentation_workflow.pdf | Conceptual | Normalization, resize, mask and ROI | Source inspected; final render pending |
| oracle_vs_predicted.svg / oracle_vs_predicted.pdf | Conceptual | Separately trained classifiers and crop sources | Source inspected; final render pending |
| F05_historical_3D_training_loss.png / F04_historical_3D_training_dice.png | Historical plot | 25 training epochs | PNG viewed; raw epoch log not in repository |
| preliminary_3d_segmentation_verified.pdf | MRI/masks | Three recovered cases; volume metrics | Source correspondence documented; binary rendering pending |
| nnUNet_3D_training_progress.png | Historical plot | Fold 0, epochs 0-4; pseudo Dice | PNG viewed; full history unresolved |
| nnunet_segmentation_roi.pdf | MRI/masks | Selected training allocation case | Rendering and primary source verification pending |
| 02_partition_metrics.png | Reconstructed plot | 600 prediction records; reconstructed train/validation | PNG viewed; title/legend explicitly reconstructed; checkpoint exposure unresolved |
| 01_confusion_matrix.png | Reconstructed plot | 600 records; TN469 FP39 FN0 TP92 | PNG viewed; counts correct; black 469 on dark cell needs contrast improvement |
| 03_roc_curve.png / 04_precision_recall_curve.png | Reconstructed plot | Combined export; ROC AUC 0.995; AP 0.972 displayed | PNG viewed; titles correct; raw probabilities absent |
| 05_probability_distribution.png | Reconstructed plot | Combined export; threshold 0.5 | PNG viewed; raw probabilities absent |
| mobilenetv3_dice_history.pdf / mobilenetv3_loss_history.pdf | Historical plot | 51 epochs; best validation Dice 0.8749 at epoch 39 | Original logs and rendering pending |
| segmentation_dice_distribution.pdf | Historical distribution | 1529 selected slices; counts not normalized | Per-slice Dice absent; rendering pending |
| efficientnet_oracle_loss_history.pdf / efficientnet_predicted_loss_history.pdf | Historical plot | Separate runs 12/17 epochs | Raw histories absent; rendering pending |
| figure20_crop_failure_by_label.pdf | Reconstructed plot | 2/1258 and 28/271 unavailable crops | Counts support rates; plot rendering pending |
| qualitative_segmentation_crops.pdf | MRI/masks | Four examples; independently normalized display panels | Primary MRI/mask identifiers and rendering pending |
| dynamic_artifact_scores.pdf | Historical scores | 88 dynamics; within-group ranks | Original probability export absent; rendering pending |
| figure23_dynamic_policy_comparison.pdf | Reconstructed plot | 88 dynamics; three policies | Counts support rates; plot rendering pending |
| figure24_matched_3d_vs_2d_comparison.pdf | Reconstructed plot | 71 dynamics; matched predictions | Counts support rates; training independence unresolved; rendering pending |

## Unused assets

- `progress.png` is byte-identical to `nnUNet_3D_training_progress.png` (Git blob `2a7f61a865ee12fca75d0e9d99c0292e3a6d2920`). The redundant progress.png copy was removed; the referenced nnUNet_3D_training_progress.png is retained.
- `sample.png` and `sam_overview2.png` are not active chapter figures; retain pending provenance and attribution review.

## Data availability and build

The inspected repository tree contains no raw CSV/JSON prediction exports, per-slice Dice records, epoch logs, model checkpoints or generation scripts for the existing result charts. The prior audit documents numerical reconstruction and remaining evidence gaps. Do not digitize or invent curves to replace missing data. Obtain original per-slice values and epoch logs before normalized histogram or common-axis plots are produced. Recover source MRI/mask identifiers and confirm permissions before final submission.

The repository has no compiled thesis PDF and the Actions artifact list was empty. Binary PNGs were retrieved via base64 and viewed; existing PDF assets can be retrieved as bytes but no PDF renderer was available in the connected repository execution environment. A full checkout could not be downloaded in the local environment. A complete LaTeX/Biber build and rendered page review remain necessary. The institutional title-page figure is outside the experimental figure register and should be checked in that review.

## Methodology diagram remediation

Five original conceptual diagrams were redrawn from the existing SVGs and Methods descriptions using consistent Helvetica-family typography and vector geometry. SVG and PDF versions share drawing primitives. Active Methods inclusions now use PDF. PDF object offsets and source consistency checked; rendered-page verification remains open. Experimental image files were not changed. The editable SVG source is retained for every diagram.


## Evidence integration, 2026-12-11

The new evidence was calculated from archived predictions and source records without retraining. All figures below were already uploaded as PDFs to `images/`. Existing plots and numerical tables are retained; only nonduplicative figures are incorporated. The uploaded originals are not the subsequently corrected figure variants.

| Asset | Evidence / scope |
|---|---|
| F07_crop_failure_by_subject.pdf | 1,529 relevant slices; 30 crop failures across four subjects |
| F01_matched_confusion_matrices.pdf / F02_F03_roc_precision_recall.pdf | Matched 1,499 successful slices; inherited reference labels; separately trained classifiers |
| F08_classification_by_dice_group.pdf | Matched successful crops, stratified by predicted-mask Dice; descriptive |
| F10c_decision_contribution.pdf | 88 dynamics, balanced policy; exact small counts clarified in caption |
| F12a_end_to_end_latency.pdf | Offline computation for 1,499 successful and 30 failed crops; not scanner latency |
| F15_subject_exclusion_analysis.pdf | Descriptive omission of individual subjects, no retraining |
| F05b_per_subject_dice.pdf / F10d_subject_dynamic_metrics.pdf | Supplementary subject-level variability; undefined class-specific rates retained |

Source: MRI_Thesis_Final_Results_Package, 2026-12-11, particularly segmentation_descriptive_statistics.csv, classification_by_dice_group.csv, decision_flag_contribution.csv, latency_descriptive_statistics.csv, subject_exclusion_metric_ranges.csv, reconstructed_3d_partition_comparison.csv, and final_3d_2d_provenance_audit.md. Recovered code and JSON records document AP-selected checkpoints and thresholds. Exact historical 3D checkpoint membership and causes of unavailable 3D inputs remain unverified. No case-level source records, MRI images or new identifiers are uploaded by this integration commit. Existing MRI figures with outdated annotations are not newly referenced. F06_per_subject_classification.pdf was absent from the repository. The extra uploaded plots are retained as assets but not included in the thesis to limit repetition and page count. Existing subject names in the appendix are replaced with consistent S1--S4 codes; this does not remove identifiers from historical commits or establish anonymization.

## Chapter 3 MRI hardware illustration, 2026-12-22

| Asset | Category | Evidence / scope | Verification and open requirements |
|---|---|---|---|
| `images/MRI illustration.png` | Reproduced literature schematic | Moser et al. (2009), *Magnetic resonance imaging methodology*, Figure 1; DOI: https://doi.org/10.1007/s00259-008-0938-3 | Uploaded image visually inspected; identifies main magnet, gradient coils, RF transmit coil, isocenter and surface RF receive coils. Publisher states CC BY-NC 2.0 (https://creativecommons.org/licenses/by-nc/2.0/). General MRI schematic, not a depiction of the thesis-specific 0.55 T scanner. No image modification made in this integration; final compiled-page review pending. |

The new illustration precedes the existing Ridgway (2010) RF pulse figure in the MRI fundamentals subsection; both are retained.

## Chapter 3 Fourier reconstruction illustration, 2026-12-22

| Asset | Category | Evidence / scope | Verification and open requirements |
|---|---|---|---|
| `images/kspace_fourier_illustration.pdf` | Original conceptual numerical illustration | Analytic 256 x 256 synthetic ellipse phantom; centred 2D FFT; full, central circular (radius 12 grid samples), and complementary peripheral masks; magnitude of inverse FFT. Source: `scripts/create_kspace_illustration.py`; NumPy 2.3.5 and Matplotlib 3.10.8. Theoretical basis: Tamir et al. (2025), DOI https://doi.org/10.1007/s10334-025-01236-4, MRI reconstruction section, Eq. 2. | Full inverse transform checked numerically against the phantom; preview visually inspected; high-pass image independently scaled and explicitly labelled. No MRI measurements, scanner data, or model results were used. Final thesis compilation and page placement pending. |

Update: The Fourier reconstruction illustration was removed from the active Chapter 3 text at the author's request. The explanatory text and equations remain; the illustration and its generation script are retained as unused repository assets.
