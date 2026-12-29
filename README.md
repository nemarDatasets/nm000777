[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm000777-blue)](https://doi.org/10.82901/nemar.nm000777)

# Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements

The original source files (`sourcedata/`) are not part of this NEMAR copy. They remain available from Figshare at https://doi.org/10.6084/m9.figshare.28904942.v1.

[![Paper DOI](https://img.shields.io/badge/Paper%20DOI-10.1038%2Fs41597--026--06803--5-blue)](https://doi.org/10.1038/s41597-026-06803-5)

BIDS (`BIDSVersion` `1.10.0`, SNIRF 1.1 + BrainVision `IEEE_FLOAT_32`) conversion of the multimodal post-stroke motor-recovery fNIRS and EEG dataset **"Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements"** from Figshare Version 1 (`10.6084/m9.figshare.28904942.v1`, https://doi.org/10.6084/m9.figshare.28904942.v1) and its *Scientific Data* descriptor (Medvedeva et al., 2026, https://doi.org/10.1038/s41597-026-06803-5).

## Dataset type: derivative (optical density + raw EEG)

- `dataset_description.json` declares `DatasetType: "derivative"` because the upstream fNIRS SNIRF recordings store optical density (`dOD` at `760` and `850` nm, BIDS channel type `NIRSCWOPTICALDENSITY`) rather than raw light intensities, converted unchanged alongside the simultaneous raw EEG/ECG/EMG recordings stored as lossless BrainVision `IEEE_FLOAT_32` (`.vhdr`/`.vmrk`/`.eeg`, converted from upstream `EEG_FIF.zip`).

## Source and citation

- **Upstream title**: `"Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements"`
- **Pinned upstream DOI & version**: https://doi.org/10.6084/m9.figshare.28904942.v1 (`Version 1`, Figshare `28904942`)
- **Creators**: Medvedeva, Aleksandra; Syrov, Nikolay; Yakovlev, Lev; Alieva, Yana; Berkmush-Antipova, Artemiy; Ivanova, Galina; Kaplan, Alexander
- **Companion *Scientific Data* article**: Medvedeva, A. et al. (2026). *Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements*. *Scientific Data*, https://doi.org/10.1038/s41597-026-06803-5.

## Licence and ethics

- **Licence**: `CC-BY-4.0` (matching the Creative Commons Attribution 4.0 International licence in the Figshare record's DataCite metadata; full official text in `LICENSE`).
- **Ethics approval** (verbatim from Medvedeva et al., *Scientific Data*, 2026, Methods > Study subjects):
  > "The research protocol was approved by the Local Ethics Committee of the Skolkovo Institute of Science and Technology (protocol № 10 dated May 18, 2023)."
  All participants provided written informed consent prior to participation.

## Dataset summary (At a glance)

- **Participants**: `16` patients with post-stroke upper-limb hemiparesis (`sub-01` through `sub-16`; `participants.tsv` records `participant_id` and `group` = `L` or `R` side of the paretic limb)
- **Sessions**: `84` BIDS session directories (`ses-1` through `ses-6` across the 16 participants)
- **Total BIDS recordings**: `941` recordings (`475` fNIRS `.snirf` recordings totaling `23.20` hours + `466` simultaneous EEG/ECG/EMG BrainVision `.vhdr`/`.vmrk`/`.eeg` recordings totaling `21.28` hours)
- **Tasks**: `left` (`task-left`, 237 fNIRS runs) and `right` (`task-right`, 238 fNIRS runs), indicating the target hand cued for movement
- **Per-recording channel counts**:
  - **fNIRS (`sub-*/ses-*/nirs/*_nirs.snirf`)**: `140` `NIRSCWOPTICALDENSITY` channels per recording (`70` source-detector pairs across `24` sources and `22` active detectors x `2` wavelengths `760`/`850` nm; `66,500` channels summed across 475 runs) on NIRx NIRSport 16x16 + NIRSport 8x8
  - **EEG/ECG/EMG (`sub-*/ses-*/eeg/*_eeg.vhdr`)**: `11` channels per recording (`8` EEG + `1` ECG + `2` hand-muscle EMG channels; `5,126` channels summed across 466 runs) on MCS NVX-52
- **Sampling rates**: `13.56 Hz` (`13.5634 Hz` exact) for fNIRS SNIRF recordings and `500 Hz` (`500.0 Hz`) for EEG/ECG/EMG BrainVision recordings

## Clinical acquisition-date anonymization and omitted source files

1. **BrainVision headers & markers (`466` sets under `sub-*/ses-*/eeg/*.vhdr`, `*.vmrk`, `*.eeg`)**: Reconverted from the full-precision upstream Figshare `EEG_FIF.zip` floating-point `.fif` recordings to lossless BrainVision `IEEE_FLOAT_32` (`pybv.write_brainvision`), replacing the superseded quantized 16-bit `.edf` files. The `New Segment` date timestamp was stripped from all 466 `.vmrk` marker files so no acquisition date is retained. Five flat `A1`/`A2` channels (`sub-04_ses-1_task-left_run-3`, `sub-04_ses-1_task-right_run-2`, `sub-11_ses-5_task-left_run-3`, `sub-12_ses-5_task-left_run-1`, `sub-12_ses-5_task-right_run-2`) are marked `status="bad"` (`status_description="flat"`) in their `*_channels.tsv` files.
2. **SNIRF headers (`475` files under `sub-*/ses-*/nirs/*.snirf`)**: Rebuilt value-by-value as fresh HDF5 `w`-mode files (`gzip=1`) with anonymized placeholder `/nirs/metaDataTags/MeasurementDate` (`1985-01-01`) and `MeasurementTime` (`00:00:00`); `SubjectID` holds the participant number without the `sub-` prefix (`01`..`16`), and non-essential free-text tags were removed. Optical density time series, time vectors, probe geometry, and stimulus tables are preserved unchanged.
3. **Omitted upstream files**: None of the seven Figshare files is shipped in its original form.
   - `EEG_EDF.zip`, `EEG_FIF.zip`, `FNIRS_FIF.zip` and `FNIRS_SNIRF.zip` are represented here by the converted BIDS recordings. The 12 EDF runs without a paired fNIRS run were not converted.
   - `Patients scales.xlsx` (clinical scales, with date strings), `Preprocessing.ipynb` and `README.txt` are not included.
   - `sub-01` to `sub-16` use the anonymous subject numbers of the Figshare release.

## Conversion, events, optodes, and known issues

- **fNIRS conversion & events**: `dataTimeSeries` stored channel-by-time in the upstream SNIRF files was transposed to standard SNIRF 1.1 time-by-channel layout without altering values (`dataType` `99999`/`dOD`), verified across all 475 runs with `mne.io.read_raw_snirf`. `5,698` fNIRS event rows in `*_events.tsv` come from the upstream `events/*_evt.txt` tables (`1` = `flash_l`, `2` = `flash_r`, verified against upstream FIF annotations; original 24-row code-32 placeholder `stim` groups remain inside the SNIRF files as released).
- **EEG conversion & synchronization**: `466` BrainVision `IEEE_FLOAT_32` recordings matching an fNIRS run (reconverted from upstream `EEG_FIF.zip`) are stored under `sub-*/ses-*/eeg/` with `*_events.tsv` and BrainVision `.vmrk` stimulus markers, synchronized across all 466 shared runs (per-run report in `code/modalities/eeg_report.json`).
- **EEG channel names**: names are kept as stored in the source EDF files, and they differ between runs. 453 runs use `FCC3`, `FCC4`, `CCP3`, `CCP4`, `FCC5`, `A1`, `FCC6`, `A2`, `RH`, `LH`, `EKG`; the other 13 use `F7`, `F3`, `F4`, `F8`, `C3`, `C4`, `A1`, `A2`, `right EDC`, `left EDC`, `EKG`. The paper lists the EEG sites as FCC3, FCC4, FCC5, FCC6, CCP3 and CCP4, "with 'T9' and 'T10' as reference". The release does not explain the second set of names, so do not treat those 13 runs as recorded from other scalp sites without checking.
- **Known probe coordinate issues**: Template 3-D optode positions (`10-5` landmarks, `NIRSCoordinateSystem: "Other"`) are preserved as released. Two upstream discrepancies are documented: (1) detectors `D19`, `D20`, and `D21` carry implausible template coordinates yielding 64–137 mm distances on 9 of the 70 pairs (versus 29.9–41.1 mm on the other 61 pairs; signals are kept, do not use `D19`–`D21` coordinates for distance scaling); (2) the *Scientific Data* article states 24 detectors whereas the deposited data contain 22 active detectors after one malfunctioning detector and its symmetric channels were excluded upstream.

Note: Any timestamps appearing in `derivatives/neuralreport/` or `code/` provenance records reflect automated QC processing or upstream download/retrieval times, not participant recording/acquisition dates.
- **Dark channels**: `S20_D21` at 760 and 850 nm in `sub-04` `ses-6` `task-right` `run-3` receives almost no light and shows no heartbeat; both rows are marked `bad` in `channels.tsv`. The same pair is dark in most of `run-2` but shows a heartbeat there, so it stays `good`. The signals are unchanged.

## Directory layout

```text
nm000777/
├── dataset_description.json
├── README
├── CHANGES
├── LICENSE
├── participants.tsv
├── participants.json
├── task-left_events.json
├── task-right_events.json
├── sub-01/ .. sub-16/            # 16 participant directories (84 ses-* session folders total)
│   └── ses-1/ .. ses-6/
│       ├── nirs/                 # 475 runs: *_nirs.snirf, *_nirs.json, *_channels.tsv, *_events.tsv, *_coordsystem.json, *_optodes.tsv
│       └── eeg/                  # 466 runs: *_eeg.vhdr, *_eeg.vmrk, *_eeg.eeg, *_eeg.json, *_channels.tsv, *_events.tsv, *_events.json
├── derivatives/
│   ├── fnirs-montage/            # 3-D optode and channel montage tables
│   └── neuralreport/             # dataset_description.json, README.md, summary.json, report.html
└── code/                         # Conversion, modalities, pipeline, processing, and QC scripts
```

## Ethics

> "The research protocol was approved by the Local Ethics Committee of the Skolkovo Institute of Science and Technology (protocol № 10 dated May 18, 2023)."
