"""nm000777 / figshare_28904942 (Medvedeva et al. 2026, post-stroke multisession fNIRS-EEG): EEG_EDF.zip holds one EDF per
fNIRS run, named like the fNIRS files: [LR]_<nn>_session<k>_<left|right><r>.edf. The fNIRS conversion took subject <nn>,
session <k>, task <left|right> and run <r> from those names (scripts/fnirs_bids/configs/figshare_28904942.json); the EEG
of the same name is added with the same labels. The EDF files (written by MNE: EDF+ annotations flash_l / flash_r and
BAD_ACQ_SKIP) are copied; the header is anonymised by the deposit's date policy. Channel types: EKG -> ECG; 'right EDC',
'left EDC', 'RH', 'LH' (hand extensor EMG; the release README: 'EEG ... accompanied by ECG and EMG recordings') -> EMG;
all other channels EEG (including the ear references A1, A2). EEG_FIF.zip holds the same runs in FIF and is not added.
"""
from __future__ import annotations

import os
import re
import zipfile

from .common import eeg_item, line_noise, summarise, sync_details, sync_sentence, units_sentence, write_deposit_report

RX = re.compile(r'^(?:.*/)?([LR])_(\d+)_session(\d+)_(left|right)(\d)\.edf$')
EMG = {'right EDC', 'left EDC', 'RH', 'LH'}


def convert(ctx):
    import mne
    mne.set_log_level('ERROR')
    zf = zipfile.ZipFile(os.path.join(ctx.release, 'EEG_EDF.zip'))
    names = sorted(i.filename for i in zf.infolist() if i.filename.endswith('.edf'))
    ctx.report['source_files'] = len(names)
    xdir = os.path.join(ctx.scratch, 'x')
    os.makedirs(xdir, exist_ok=True)
    emg_seen, lines = set(), {}
    for n in names:
        m = RX.match(n)
        if not m:
            ctx.report['skipped'].append({'source': n, 'reason': 'file name does not follow the release pattern'})
            continue
        _, code, k, task, r = m.groups()
        sub = ctx.submap.get(code)
        if sub is None or not any(x['sub'] == sub and x['ses'] == k and x['task'] == task and x['run'] == r for x in ctx.runs):
            ctx.report['skipped'].append({'source': n, 'reason': 'no fNIRS recording of this session/task/run in the deposit'})
            continue
        p = os.path.join(xdir, os.path.basename(n))
        with zf.open(n) as src, open(p, 'wb') as dst:
            while True:
                b = src.read(16 << 20)
                if not b:
                    break
                dst.write(b)
        raw = mne.io.read_raw_edf(p, preload=False, verbose=False)
        types = {}
        for c in raw.ch_names:
            if c == 'EKG':
                types[c] = 'ecg'
            elif c in EMG:
                types[c] = 'emg'
                emg_seen.add(c)
        raw.set_channel_types(types)
        lf = line_noise(raw)[0]
        lines[str(lf)] = lines.get(str(lf), 0) + 1
        desc = {c: {'description': 'hand extensor EMG (release README: EEG accompanied by ECG and EMG)'} for c in raw.ch_names
                if c in EMG}
        desc.update({c: {'description': 'ECG'} for c in raw.ch_names if c == 'EKG'})
        eeg_item(ctx, raw, sub, task, ses=k, run=r, source=n, copy_of=p, channels_extra=desc,
                 sidecar={'PowerLineFrequency': lf if lf else 'n/a', 'EEGReference': 'n/a'},
                 sync_filter=lambda tt: tt in ('flash_l', 'flash_r'), nirs_trial_types={'flash_l', 'flash_r'})
        os.remove(p)
    s = summarise(ctx)
    ctx.report['summary'] = s
    ctx.report['line_noise_decision'] = {'per_recording_detected': lines}
    write_deposit_report(ctx, 'EEG')
    nskip = len(ctx.report['skipped'])
    section = f"""## EEG (added to this copy)

- The release file EEG_EDF.zip holds one EEG recording per fNIRS run, named like the fNIRS files. The {s['n']} recordings that have an fNIRS run in this copy ({s['subjects']} subjects) were added under sub-*/ses-*/eeg/ with the subject, session, task and run labels of the fNIRS files. Total duration {s['hours']} h; sampling rate {', '.join(str(x) for x in s['sfreqs'])} Hz. {('Not added: ' + str(nskip) + ' EEG files without an fNIRS run in this copy (they stay in the source release).') if nskip else ''}
- The EDF data records are the release's bytes (checked for all {s['copies_equal']} files); only the EDF header was anonymised (patient and recording fields 'X', start date by the convention of this copy). EEG_FIF.zip holds the same runs in FIF and is not added.
- Channels (counts over all recordings): {s['types']}. EKG is typed ECG and the hand-muscle channels ({', '.join(sorted(emg_seen))}) EMG, following the release README ('EEG signals ... accompanied by ECG and EMG recordings'); the electrode set differs between subjects as in the release. {units_sentence(s, 'the EDF headers')}
- Events: the EDF+ annotations of each file (flash_l, flash_r: side of the flashing cue, as in the fNIRS events; BAD_ACQ_SKIP: acquisition gap marked by the release's export), one events.tsv row per annotation. Sync with the fNIRS run (flash_l/flash_r onsets against the fNIRS events.tsv, one constant offset per run, tolerance 0.1 s or 1.5 fNIRS samples, whichever is larger): {sync_sentence(s)}. {sync_details(ctx)} Per-run numbers are in code/modalities/eeg_report.json.
- PowerLineFrequency: from the EEG spectrum of each recording (n/a where neither 50 nor 60 Hz stands out); EEGReference: not stated in the release (n/a).
"""
    replace = [('- Not converted: EEG recordings (EEG_FIF.zip, EEG_EDF.zip, with ECG and EMG), the FIF copies of the fNIRS recordings '
                '(FNIRS_FIF.zip), the event tables events/*_evt.txt, Preprocessing.ipynb and Patients scales.xlsx. They stay '
                'available from the source repository.',
                "- The EEG recordings of EEG_EDF.zip (with ECG and EMG) are included (section 'EEG (added to this copy)'). Not "
                'converted: the FIF copies of the EEG and fNIRS recordings (EEG_FIF.zip, FNIRS_FIF.zip), the event tables '
                'events/*_evt.txt, Preprocessing.ipynb and Patients scales.xlsx. They stay available from the source repository.')]
    changes = (f"- Added EEG: {s['n']} EDF recordings ({s['subjects']} subjects, one per fNIRS run, with ECG and hand EMG) under "
               "sub-*/ses-*/eeg/, copied from EEG_EDF.zip with anonymised EDF headers; events from the EDF+ annotations; "
               "code/modalities/ (converter and per-run report); README section 'EEG (added to this copy)'; dataset_description "
               "GeneratedBy entry for the conversion.")
    return {'modalities': ['EEG'], 'readme_section': section, 'readme_replace': replace, 'changes': changes,
            'proposed_name': None}   # the deposit name already says fNIRS-EEG
