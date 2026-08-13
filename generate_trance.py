from midiutil import MIDIFile
import os

BPM = 138
TICKS_PER_QUARTER = 480

NOTES = {
    'A2': 45, 'B2': 47, 'C3': 48, 'D3': 50, 'E3': 52, 'F3': 53, 'G3': 55,
    'A3': 57, 'B3': 59, 'C4': 60, 'D4': 62, 'E4': 64, 'F4': 65, 'G4': 67,
    'A4': 69, 'B4': 71, 'C5': 72, 'D5': 74, 'E5': 76, 'F5': 77, 'G5': 79,
    'A5': 81, 'B5': 83, 'C6': 84,
}

CHORDS = {
    'Am': [NOTES['A3'], NOTES['C4'], NOTES['E4'], NOTES['A4']],
    'F':  [NOTES['F3'], NOTES['A3'], NOTES['C4'], NOTES['F4']],
    'C':  [NOTES['C3'], NOTES['E3'], NOTES['G3'], NOTES['C4']],
    'G':  [NOTES['G3'], NOTES['B3'], NOTES['D4'], NOTES['G4']],
}

PROGRESSION = ['Am', 'F', 'C', 'G']
BARS_PER_CHORD = 2
TOTAL_BARS = BARS_PER_CHORD * len(PROGRESSION) * 2

VELOCITY_ARP = 100
VELOCITY_BASS = 110
VELOCITY_PAD = 80

NOTE_LENGTH_16TH = 0.25
NOTE_LENGTH_8TH = 0.5
NOTE_LENGTH_QUARTER = 1.0

midi = MIDIFile(3, adjust_origin=False, deinterleave=False)
midi.addTempo(0, 0, BPM)

midi.addProgramChange(0, 0, 0, 62)
midi.addProgramChange(0, 1, 0, 81)
midi.addProgramChange(0, 2, 0, 39)

time = 0.0
for bar in range(TOTAL_BARS):
    chord_idx = (bar // BARS_PER_CHORD) % len(PROGRESSION)
    chord_name = PROGRESSION[chord_idx]
    chord = CHORDS[chord_name]

    root = chord[0]
    third = chord[1]
    fifth = chord[2]
    octave = chord[3]

    for sixteenth in range(16):
        pattern_pos = sixteenth % 8

        if pattern_pos == 0:
            note = octave
        elif pattern_pos == 1:
            note = fifth
        elif pattern_pos == 2:
            note = octave
        elif pattern_pos == 3:
            note = third
        elif pattern_pos == 4:
            note = octave
        elif pattern_pos == 5:
            note = fifth
        elif pattern_pos == 6:
            note = third + 12
        elif pattern_pos == 7:
            note = fifth

        note_start = time + sixteenth * NOTE_LENGTH_16TH
        midi.addNote(0, 0, note, note_start, NOTE_LENGTH_16TH * 0.9, VELOCITY_ARP)

    bass_note = root - 12
    for beat in range(4):
        beat_start = time + beat * NOTE_LENGTH_QUARTER
        midi.addNote(0, 1, bass_note, beat_start, NOTE_LENGTH_QUARTER * 0.95, VELOCITY_BASS)

    for step, chord_note in enumerate(chord):
        pad_note = chord_note + 12
        midi.addNote(0, 2, pad_note, time, NOTE_LENGTH_QUARTER * 4, VELOCITY_PAD)

    time += NOTE_LENGTH_QUARTER * 4

output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trance_arpeggio_Am_138.mid')
with open(output_path, 'wb') as f:
    midi.writeFile(f)

print('=' * 50)
print('  MIDI FILE GENERATED!')
print('=' * 50)
print(f'  File: {os.path.basename(output_path)}')
print(f'  Path: {output_path}')
print(f'  Key: A minor')
print(f'  BPM: {BPM}')
print(f'  Bars: {TOTAL_BARS}')
print(f'  Chord progression: {" - ".join(PROGRESSION)}')
print(f'  Tracks:')
print(f'    Track 0 - Arpeggio (Synth Lead 1, preset 62)')
print(f'    Track 1 - Bass (Lead 2 Sawtooth, preset 81)')
print(f'    Track 2 - Pad (Synth Pad 3, preset 39)')
print('=' * 50)
print('  Double click the .mid file to listen!')
print('=' * 50)
