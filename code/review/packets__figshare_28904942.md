# Review packet: figshare_28904942

- cid: figshare:28904942 | family: snirf | census format: snirf | device: NIRx | licence: CC-BY-4.0 | census hours 23.2 | census participants 16
- BIDS tree: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/work/figshare_28904942/bids
- converter snapshot: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/778b30764e/scripts/fnirs_bids (commit 778b30764e)
- dataset config: /voyager/ceph/groups/sdp190/bpinto/fnirs-bids-20261104/code/778b30764e/scripts/fnirs_bids/configs/figshare_28904942.json

## Gate report
```json
{
 "id": "figshare_28904942",
 "validator": {
  "rc": 0,
  "errors": 0,
  "warnings": 10257,
  "codes": {
   "warning:SIDECAR_KEY_RECOMMENDED": 9500,
   "warning:JSON_KEY_RECOMMENDED": 757
  },
  "schema": "1.2.7",
  "validator": null
 },
 "roundtrip": {
  "n": 475,
  "ok": 475,
  "data_exact": 475,
  "n_times_ok": 475,
  "time_equal": 475,
  "mne_ok": 475
 },
 "events": {
  "expected": 5698,
  "tsv": 5698,
  "src_stim_rows": 11400,
  "duplicate_rows": 0,
  "placeholder_rows": 0,
  "from_source_events_tsv": 0
 },
 "warnings": [],
 "privacy": {
  "n_files": 2075,
  "findings": 0,
  "kinds": {},
  "tokens_checked": 0
 },
 "files": 2075,
 "bytes": 5717770266,
 "subjects": 16,
 "hours": 23.201,
 "verdict": "GATE_OK",
 "reasons": []
}
```
## Conversion report summary
- selected format snirf; formats seen {'snirf': 475, 'duplicates_by_fingerprint': 0, 'added_from_listing': 0, 'listing_copies': 0}; selected 475; ok 475; fail 0; subjects 16 (census measured unknown); hours 23.201; subject rules {'regex': 475}
- errors: 0
- first and last recordings (of 475):
  - {"bids": "sub-01/ses-2/nirs/sub-01_ses-2_task-left_run-1_nirs.snirf", "n_times_src": 2131, "n_times_out": 2131, "n_ch_src": 140, "data_exact": true, "time_equal": true, "events_src": 24, "events_tsv": 12, "events_from": "events_file", "fs": 13.5634, "duration_s": 157.114, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0, "transposed_data": 1, "data_type_override": 140}, "notes": ["measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged", "dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged", "events.tsv from the release files events/<recording>_
  - {"bids": "sub-01/ses-2/nirs/sub-01_ses-2_task-left_run-2_nirs.snirf", "n_times_src": 2130, "n_times_out": 2130, "n_ch_src": 140, "data_exact": true, "time_equal": true, "events_src": 24, "events_tsv": 12, "events_from": "events_file", "fs": 13.5634, "duration_s": 157.041, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0, "transposed_data": 1, "data_type_override": 140}, "notes": ["measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged", "dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged", "events.tsv from the release files events/<recording>_
  - {"bids": "sub-01/ses-2/nirs/sub-01_ses-2_task-right_run-2_nirs.snirf", "n_times_src": 2166, "n_times_out": 2166, "n_ch_src": 140, "data_exact": true, "time_equal": true, "events_src": 24, "events_tsv": 12, "events_from": "events_file", "fs": 13.5634, "duration_s": 159.695, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0, "transposed_data": 1, "data_type_override": 140}, "notes": ["measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged", "dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged", "events.tsv from the release files events/<recording>
  - {"bids": "sub-16/ses-5/nirs/sub-16_ses-5_task-right_run-2_nirs.snirf", "n_times_src": 2109, "n_times_out": 2109, "n_ch_src": 140, "data_exact": true, "time_equal": true, "events_src": 24, "events_tsv": 12, "events_from": "events_file", "fs": 13.5634, "duration_s": 155.492, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0, "transposed_data": 1, "data_type_override": 140}, "notes": ["measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged", "dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged", "events.tsv from the release files events/<recording>
  - {"bids": "sub-16/ses-5/nirs/sub-16_ses-5_task-right_run-3_nirs.snirf", "n_times_src": 2130, "n_times_out": 2130, "n_ch_src": 140, "data_exact": true, "time_equal": true, "events_src": 24, "events_tsv": 12, "events_from": "events_file", "fs": 13.5634, "duration_s": 157.041, "pos_dim": 3, "mne_ok": true, "edits": {"subject_id": 1, "date": 1, "dropped_tags": 0, "kept_tags": 5, "extra_nirs_blocks": 0, "renamed_block": 0, "transposed_data": 1, "data_type_override": 140}, "notes": ["measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged", "dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged", "events.tsv from the release files events/<recording>
- aggregates over recordings: {'data_exact': 475, 'time_equal': 475, 'mne_ok': 475, 'optodes_differ_from_first_run': 0, 'pos_dim_3': 475, 'events_from_events_file': 475}

## Tree (top level + first subject; tree total 2075 files)
- README
- code
- dataset_description.json
- participants.json
- participants.tsv
- sub-01
- sub-02
- sub-03
- sub-04
- sub-05
- sub-06
- sub-07
- sub-08
- sub-09
- sub-10
- sub-11
- sub-12
- sub-13
- sub-14
- sub-15
- sub-16
- task-left_events.json
- task-right_events.json
- sub-01/ses-4/nirs/sub-01_ses-4_task-left_run-2_nirs.json
- sub-01/ses-4/nirs/sub-01_ses-4_coordsystem.json

## dataset_description.json
```
{
  "Name": "Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements",
  "BIDSVersion": "1.10.0",
  "DatasetType": "raw",
  "License": "CC-BY-4.0",
  "Authors": [
    "Medvedeva, Aleksandra",
    "Syrov, Nikolay",
    "Yakovlev, Lev",
    "Alieva, Yana",
    "Berkmush-Antipova, Artemiy",
    "Ivanova, Galina",
    "Kaplan, Alexander"
  ],
  "ReferencesAndLinks": [
    "https://doi.org/10.6084/m9.figshare.28904942",
    "https://doi.org/10.1038/s41597-026-06803-5"
  ],
  "GeneratedBy": [
    {
      "Name": "fnirs_bids converter (ieeg-discovery-agent, scripts/fnirs_bids)",
      "Version": "778b30764e",
      "CodeURL": "https://github.com/bruAristimunha/ieeg-discovery-agent/tree/fnirs-bids/scripts/fnirs_bids",
      "Description": "Conversion of the public release to BIDS-NIRS for a private NEMAR copy"
    }
  ],
  "SourceDatasets": [
    {
      "DOI": "doi:10.6084/m9.figshare.28904942",
      "URL": "https://doi.org/10.6084/m9.figshare.28904942"
    }
  ],
  "HowToAcknowledge": "Please cite the original data release and the associated paper (doi:10.1038/s41597-026-06803-5)."
}

```
## participants.tsv
```
participant_id	group
sub-01	L
sub-02	R
sub-03	R
sub-04	L
sub-05	L
sub-06	L
sub-07	R
sub-08	L
sub-09	L
sub-10	R
sub-11	L
sub-12	L
sub-13	R
sub-14	L
sub-15	L
sub-16	R

```
## participants.json
```
{
  "participant_id": {
    "Description": "BIDS subject label (source code kept when it is a plain code; otherwise replaced by p### to avoid identifying names)"
  },
  "group": {
    "Description": "Group as given in the source"
  }
}

```
## README
```
# Multisession fNIRS-EEG data of Post-Stroke Motor Recovery: Recordings During Intact and Paretic Hand Movements

Private NEMAR copy of a public fNIRS data release, converted to BIDS-NIRS (BIDS 1.10, SNIRF). It is not for publication by this deposit; please obtain and cite the original release.

## Original description (repository metadata, shortened)

EEG and fNIRS data are provided in the FIF format, which is compatible with the MNE-Python library (Gramfort et al., 2013). In addition, EEG recordings are also available in EDF format, and fNIRS recordings in .snirf format. The fNIRS .snirf files are accompanied by event files as .txt tables, [...]

## Source

- Repository: figshare (figshare:28904942)
- Dataset DOI: https://doi.org/10.6084/m9.figshare.28904942
- URL: https://doi.org/10.6084/m9.figshare.28904942
- Creators (repository metadata): Medvedeva, Aleksandra; Syrov, Nikolay; Yakovlev, Lev; Alieva, Yana; Berkmush-Antipova, Artemiy; Ivanova, Galina; Kaplan, Alexander
- Publication year: 2025
- Licence stated by the source: CC-BY-4.0 (https://creativecommons.org/licenses/by/4.0/legalcode)
- Associated paper: doi:10.1038/s41597-026-06803-5 (Multisession fNIRS-EEG data of Post-Stroke Motor Recovery. Recordings During Intact and Paretic Hand Movements) [dataset config (reviewed)]

## Contents of this copy

- Recordings converted: 475 of 475 selected (snirf files in the release); subjects: 16; total duration: 23.201 h.
- fNIRS recording files found by the census, by format: {'snirf': 475}. Only the snirf files were converted.
- Other files in the release, not converted (file type: count, from the census inventory): {'fif': 940, 'edf': 478, 'ipynb': 1, 'xlsx': 1}. They stay available from the source repository.
- Not converted: EEG recordings (EEG_FIF.zip, EEG_EDF.zip, with ECG and EMG), the FIF copies of the fNIRS recordings (FNIRS_FIF.zip), the event tables events/*_evt.txt, Preprocessing.ipynb and Patients scales.xlsx. They stay available from the source repository.
- Tasks (BIDS task labels): left, right.
- Device (census): NIRx.
- Wavelengths (census, nm): 760; 850.
- Signal type: optical density at 760/850 nm (source README: 'The fNIRS signal comprises optical density data'); the SNIRF files label it raw-DC (dataType 1)
- BIDS channel types in the converted files (channel count over all runs): {'NIRSCWOPTICALDENSITY': 66500}. channels.tsv units are n/a unless the SNIRF file states a dataUnit.

## Participants

- participants.tsv lists the 16 converted subjects. Columns group come from the source participants.tsv or the recording file headers (16 subjects).
- group = side of the paretic limb (L or R), from the source file names (source README field 2).
- Clinical scales are in 'Patients scales.xlsx' of the release and are not copied.
- Census value, population: Stroke (source: paper (gold)).

## Conversion

- SNIRF files were copied object by object (signals, time, probe, stimuli and auxiliary groups unchanged). Only /nirs/metaDataTags was rewritten: SubjectID set to the BIDS label, MeasurementDate reduced to year-month-01 (or set to unknown when the tag held no date), and tags outside a technical allow-list (units, manufacturer, model, software version, measurement time of day) dropped.
- Subject labels: plain source codes are kept; other source codes (names, initials, dates in folder names) are replaced by p###. The source-file -> BIDS mapping is kept by the depositor and not included.
- No signal was filtered, resampled, cropped or rescaled. The conversion was checked by re-reading every output SNIRF and comparing samples, time vector and channel list with the source file (all equal), and by counting events independently in the source.
- 475 of 475 converted files open with mne.io.read_raw_snirf (MNE-Python).
- Original files are not included under sourcedata/ in this copy (they keep acquisition dates and source folder names that this copy removes); they remain available from the source repository.
- Notes from the readers: dataTimeSeries stored channel x time in the source is written time x channel (SNIRF layout); values unchanged; events.tsv from the release files events/<recording>_evt.txt (rows: sample index, 0, code; onset = sample / sampling rate); code 1 = flash_l and 2 = flash_r as labelled by the release FIF annotations (checked on 6 recordings: 72/72 labels agree, onsets within 1e-5 s). The SNIRF stim groups (a placeholder list of 24 identical code-32 events, mostly after the end of the recording) are kept in the SNIRF files as released; measurementList dataType of 140 channels set to 99999/dOD (release README.txt: 'The fNIRS signal comprises optical density data recorded at wavelengths of 760 nm and 850 nm' (the SNIRF files store dataType 1, dataTypeLabel raw-DC)); values unchanged.

## Optode positions

- Positions stored in the source files were kept as they are (dimensions seen: [3]). Coordinate frame: Optode positions as stored in the source SNIRF probe, on a template head with 10-5 landmarks (probe landmarkPos3D); the frame is not named in the source, positions were not digitised per subject
- Census position class: (a) MNI / template 3D.

## Events

- 5698 events over all runs, one events.tsv per run with events. For 475 runs the events come from release files other than the recording file or from the schedule the release states (see the notes below); the SNIRF stim groups are kept as in the source.
- Task label = target hand of the run (task-left, task-right); session = rehabilitation session 1-6 (session 1 = first day of rehabilitation); run = run number in the file name. Source README: 'flash_l' / 'flash_r' = side of the flashing visual stimulus; the stimulus on the target side is the movement cue, the other side is non-target (no movement).
- Condition labels found by the census (in the release files; not necessarily in events.tsv): 32.

## Known gaps

- the SNIRF stim groups of the release hold a placeholder list (24 identical code-32 events); they are kept in the SNIRF files as released, events.tsv holds the release's events/*_evt.txt events.


```
## sample sub-01/ses-2/nirs/sub-01_ses-2_task-left_run-1_nirs.json
```
{
  "TaskName": "left",
  "SamplingFrequency": 13.5634,
  "NIRSChannelCount": 140,
  "NIRSSourceOptodeCount": 24,
  "NIRSDetectorOptodeCount": 22,
  "RecordingDuration": 157.114,
  "RecordingType": "continuous",
  "Manufacturer": "NIRx Medizintechnik GmbH"
}

```
## sample sub-01/ses-2/nirs/sub-01_ses-2_task-left_run-1_channels.tsv
```
name	type	source	detector	wavelength_nominal	units	status
S1_D1 760	NIRSCWOPTICALDENSITY	S1	D1	760.0	n/a	good
S1_D3 760	NIRSCWOPTICALDENSITY	S1	D3	760.0	n/a	good
S2_D1 760	NIRSCWOPTICALDENSITY	S2	D1	760.0	n/a	good
S2_D2 760	NIRSCWOPTICALDENSITY	S2	D2	760.0	n/a	good
S2_D4 760	NIRSCWOPTICALDENSITY	S2	D4	760.0	n/a	good
S2_D22 760	NIRSCWOPTICALDENSITY	S2	D22	760.0	n/a	good
S3_D1 760	NIRSCWOPTICALDENSITY	S3	D1	760.0	n/a	good
S3_D3 760	NIRSCWOPTICALDENSITY	S3	D3	760.0	n/a	good
S3_D4 760	NIRSCWOPTICALDENSITY	S3	D4	760.0	n/a	good
S3_D5 760	NIRSCWOPTICALDENSITY	S3	D5	760.0	n/a	good
S4_D2 760	NIRSCWOPTICALDENSITY	S4	D2	760.0	n/a	good
S4_D4 760	NIRSCWOPTICALDENSITY	S4	D4	760.0	n/a	good
S4_D6 760	NIRSCWOPTICALDENSITY	S4	D6	760.0	n/a	good
S4_D20 760	NIRSCWOPTICALDENSITY	S4	D20	760.0	n/a	good
S5_D3 760	NIRSCWOPTICALDENSITY	S5	D3	760.0	n/a	good
S5_D5 760	NIRSCWOPTICALDENSITY	S5	D5	760.0	n/a	good
S5_D7 760	NIRSCWOPTICALDENSITY	S5	D7	760.0	n/a	good
S5_D18 760	NIRSCWOPTICALDENSITY	S5	D18	760.0	n/a	good
S6_D4 760	NIRSCWOPTICALDENSITY	S6	D4	760.0	n/a	good
S6_D5 760	NIRSCWOPTICALDENSITY	S6	D5	760.0	n/a	good
S6_D6 760	NIRSCWOPTICALDENSITY	S6	D6	760.0	n/a	good
S6_D8 760	NIRSCWOPTICALDENSITY	S6	D8	760.0	n/a	good
S7_D5 760	NIRSCWOPTICALDENSITY	S7	D5	760.0	n/a	good
S7_D7 760	NIRSCWOPTICALDENSITY	S7	D7	760.0	n/a	good
S7_D8 760	NIRSCWOPTICALDENSITY	S7	D8	760.0	n/a	good
S8_D6 760	NIRSCWOPTICALDENSITY	S8	D6	760.0	n/a	good
S8_D8 760	NIRSCWOPTICALDENSITY	S8	D8	760.0	n/a	good
S9_D9 760	NIRSCWOPTICALDENSITY	S
```
## sample sub-01/ses-2/nirs/sub-01_ses-2_task-left_run-1_events.tsv
```
onset	duration	trial_type	value
15.26169624	n/a	flash_r	2
26.46835241	n/a	flash_l	1
37.67500859	n/a	flash_l	1
48.80793676	n/a	flash_r	2
60.01459294	n/a	flash_l	1
71.22124911	n/a	flash_r	2
82.35417729	n/a	flash_l	1
93.56083346	n/a	flash_r	2
104.7674896	n/a	flash_r	2
115.9741458	n/a	flash_l	1
127.107074	n/a	flash_r	2
138.3137302	n/a	flash_l	1

```
## sample sub-01/ses-2/nirs/sub-01_ses-2_optodes.tsv
```
name	type	x	y	z
S1	source	-29.48	60.438	57.351
S2	source	-39.835	-9.543	89.911
S3	source	-63.1	23.879	52.682
S4	source	-69.286	-48.011	65.668
S5	source	-64.987	49.59	10.244
S6	source	-84.098	-13.846	24.756
S7	source	-79.225	13.769	-18.19
S8	source	-84.057	-46.448	-12.942
S9	source	78.937	15.204	-17.416
S10	source	84.505	-45.07	-12.301
S11	source	64.38	50.37	10.803
S12	source	83.687	-11.831	25.487
S13	source	62.315	24.986	53.08
S14	source	69.044	-46.885	66.427
S15	source	28.847	60.759	57.469
S16	source	38.717	-8.599	90.282
S17	source	35.272	78.97	16.408
S18	source	-35.609	78.819	16.092
S19	source	71.064	-77.654	26.372
S20	source	32.417	-82.593	77.94
S21	source	-32.687	-83.015	77.385
S22	source	-70.586	-78.617	25.663
S23	source	-38.829	-104.992	36.966
S24	source	38.983	-104.702	37.553
D1	detector	-35.971	27.644	77.821
D2	detector	-39.429	-48.345	92.764
D3	detector	-51.83	55.753	37.164
D4	detector	-70.634	-11.463	63.077
D5	detector	-77.435	19.001	18.879
D6	detector	-82.542	-47.309	27.8
D7	detector	-70.55	42.879	-19.263
D8	detector	-84.83	-16.239	-16.314
D9	detector	70.103	43.768	-18.472
D10	detector	84.621	-14.204	-15.575
D11	detector	76.997	20.379	19.465
D12	detector	82.818	-45.959	28.546
D13	detector	51.167	56.349	37.498
D14	detector	69.701	-9.782	63.617
D15	detector	35.174	28.261	77.967
D16	detector	38.78	-47.709	93.218
D17	detector	54.021	69.084	-17.587
D18	detector	-54.498	68.788	-18.293
D19	detector	74.377	-74.619	-6.956
D20	detector	58.143	-80.514	56.992
D21	detector	-73.
```
## sample sub-01/ses-2/nirs/sub-01_ses-2_coordsystem.json
```
{
  "NIRSCoordinateSystem": "Other",
  "NIRSCoordinateUnits": "mm",
  "NIRSCoordinateSystemDescription": "Optode positions as stored in the source SNIRF probe, on a template head with 10-5 landmarks (probe landmarkPos3D); the frame is not named in the source, positions were not digitised per subject"
}

```
