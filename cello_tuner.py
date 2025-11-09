import pygame
import numpy as np
import pyaudio
import sys

# Initialize pygame
pygame.init()

# Window settings
WIDTH, HEIGHT = 1400, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Cello Tuning System")

# Color definitions
BACKGROUND = (250, 248, 245)
ACCENT = (51, 102, 153)
TEXT_COLOR = (40, 40, 50)
NOTE_COLOR = (204, 51, 51)
INACTIVE_COLOR = (150, 150, 160)
STAFF_LINE_COLOR = (100, 100, 100)
STRING_COLORS = {
    'C': (200, 80, 80),
    'G': (80, 160, 80),
    'D': (80, 120, 200),
    'A': (220, 140, 60)
}

# Fonts
title_font = pygame.font.SysFont("arial", 38, bold=True)
subtitle_font = pygame.font.SysFont("arial", 22)
font = pygame.font.SysFont("arial", 20)
note_font = pygame.font.SysFont("arial", 90, bold=True)
small_font = pygame.font.SysFont("arial", 16)
tiny_font = pygame.font.SysFont("arial", 14)

# Audio parameters
CHUNK = 8192
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 44100

# Initialize audio stream
p = pyaudio.PyAudio()
stream = p.open(format=FORMAT,
                channels=CHANNELS,
                rate=RATE,
                input=True,
                frames_per_buffer=CHUNK)

# Complete cello notes with chromatic scale (including sharps)
CELLO_NOTES = {
    'C2': {
        'freq': 65.41, 'string': 'C', 'string_name': 'C String (4th)',
        'position': '1st Position', 'finger': '0 (Open)',
        'staff_pos': -4,
        'description': 'Open C string, lowest note'
    },
    'C#2': {
        'freq': 69.30, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '1 (low)',
        'staff_pos': -3.5,
        'description': 'C# on C string, 1st finger low'
    },
    'D2': {
        'freq': 73.42, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '1',
        'staff_pos': -3,
        'description': 'D on C string, 1st finger'
    },
    'D#2': {
        'freq': 77.78, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '1 (high) / 2 (low)',
        'staff_pos': -2.5,
        'description': 'D# on C string, between 1st and 2nd'
    },
    'E2': {
        'freq': 82.41, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '2',
        'staff_pos': -2,
        'description': 'E on C string, 2nd finger'
    },
    'F2': {
        'freq': 87.31, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '3 (low)',
        'staff_pos': -1,
        'description': 'F on C string, 3rd finger low'
    },
    'F#2': {
        'freq': 92.50, 'string': 'C', 'string_name': 'C String',
        'position': '1st Position', 'finger': '3',
        'staff_pos': -0.5,
        'description': 'F# on C string, 3rd finger'
    },
    'G2': {
        'freq': 98.00, 'string': 'G', 'string_name': 'G String (3rd)',
        'position': '1st Position', 'finger': '0 (Open)',
        'staff_pos': 0,
        'description': 'Open G string'
    },
    'G#2': {
        'freq': 103.83, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '1 (low)',
        'staff_pos': 0.5,
        'description': 'G# on G string, 1st finger low'
    },
    'A2': {
        'freq': 110.00, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '1',
        'staff_pos': 1,
        'description': 'A on G string, 1st finger'
    },
    'A#2': {
        'freq': 116.54, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '1 (high) / 2 (low)',
        'staff_pos': 1.5,
        'description': 'A# on G string'
    },
    'B2': {
        'freq': 123.47, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '2',
        'staff_pos': 2,
        'description': 'B on G string, 2nd finger'
    },
    'C3': {
        'freq': 130.81, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '3 (low)',
        'staff_pos': 3,
        'description': 'C on G string, 3rd finger low'
    },
    'C#3': {
        'freq': 138.59, 'string': 'G', 'string_name': 'G String',
        'position': '1st Position', 'finger': '3',
        'staff_pos': 3.5,
        'description': 'C# on G string, 3rd finger'
    },
    'D3': {
        'freq': 146.83, 'string': 'D', 'string_name': 'D String (2nd)',
        'position': '1st Position', 'finger': '0 (Open)',
        'staff_pos': 4,
        'description': 'Open D string'
    },
    'D#3': {
        'freq': 155.56, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '1 (low)',
        'staff_pos': 4.5,
        'description': 'D# on D string, 1st finger low'
    },
    'E3': {
        'freq': 164.81, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '1',
        'staff_pos': 5,
        'description': 'E on D string, 1st finger'
    },
    'F3': {
        'freq': 174.61, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '2 (low)',
        'staff_pos': 6,
        'description': 'F on D string, 2nd finger low'
    },
    'F#3': {
        'freq': 185.00, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '2',
        'staff_pos': 6.5,
        'description': 'F# on D string, 2nd finger'
    },
    'G3': {
        'freq': 196.00, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '3 (low)',
        'staff_pos': 7,
        'description': 'G on D string, 3rd finger low'
    },
    'G#3': {
        'freq': 207.65, 'string': 'D', 'string_name': 'D String',
        'position': '1st Position', 'finger': '3',
        'staff_pos': 7.5,
        'description': 'G# on D string, 3rd finger'
    },
    'A3': {
        'freq': 220.00, 'string': 'A', 'string_name': 'A String (1st)',
        'position': '1st Position', 'finger': '0 (Open)',
        'staff_pos': 8,
        'description': 'Open A string'
    },
    'A#3': {
        'freq': 233.08, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '1 (low)',
        'staff_pos': 8.5,
        'description': 'A# on A string, 1st finger low'
    },
    'B3': {
        'freq': 246.94, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '1',
        'staff_pos': 9,
        'description': 'B on A string, 1st finger'
    },
    'C4': {
        'freq': 261.63, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '2 (low)',
        'staff_pos': 10,
        'description': 'Middle C, 2nd finger low'
    },
    'C#4': {
        'freq': 277.18, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '2',
        'staff_pos': 10.5,
        'description': 'C# on A string, 2nd finger'
    },
    'D4': {
        'freq': 293.66, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '3 (low)',
        'staff_pos': 11,
        'description': 'D on A string, 3rd finger low'
    },
    'D#4': {
        'freq': 311.13, 'string': 'A', 'string_name': 'A String',
        'position': '1st Position', 'finger': '3',
        'staff_pos': 11.5,
        'description': 'D# on A string, 3rd finger'
    },
    'E4': {
        'freq': 329.63, 'string': 'A', 'string_name': 'A String',
        'position': '2nd Position', 'finger': '1',
        'staff_pos': 12,
        'description': 'E on A string, 2nd position'
    },
    'F4': {
        'freq': 349.23, 'string': 'A', 'string_name': 'A String',
        'position': '2nd Position', 'finger': '2 (low)',
        'staff_pos': 13,
        'description': 'F on A string, 2nd position'
    },
    'F#4': {
        'freq': 369.99, 'string': 'A', 'string_name': 'A String',
        'position': '2nd Position', 'finger': '2',
        'staff_pos': 13.5,
        'description': 'F# on A string, 2nd position'
    },
    'G4': {
        'freq': 392.00, 'string': 'A', 'string_name': 'A String',
        'position': '2nd Position', 'finger': '3',
        'staff_pos': 14,
        'description': 'G on A string, 2nd position'
    },
    'A4': {
        'freq': 440.00, 'string': 'A', 'string_name': 'A String',
        'position': '3rd Position', 'finger': '1',
        'staff_pos': 15,
        'description': 'A440, 3rd position'
    },
}

# All note frequencies
NOTE_FREQUENCIES = {name: info['freq'] for name, info in CELLO_NOTES.items()}


def calculate_volume(data):
    return np.sqrt(np.mean(data ** 2))


def find_closest_note(frequency):
    if frequency <= 0:
        return None, 0, 0

    closest_note = None
    min_diff = float('inf')

    for note_name, note_freq in NOTE_FREQUENCIES.items():
        diff = abs(frequency - note_freq)
        if diff < min_diff:
            min_diff = diff
            closest_note = note_name

    if closest_note and min_diff < 50:
        cents = 1200 * np.log2(frequency / NOTE_FREQUENCIES[closest_note])
        return closest_note, cents, min_diff

    return None, 0, 0


def yin_pitch_detection(data, sample_rate, min_freq=60, max_freq=600):
    window = np.hanning(len(data))
    data_windowed = data * window

    tau_min = int(sample_rate / max_freq)
    tau_max = int(sample_rate / min_freq)

    diff = np.zeros(tau_max)
    for tau in range(tau_min, tau_max):
        diff[tau] = np.sum((data_windowed[tau:] - data_windowed[:-tau]) ** 2)

    cmndf = np.zeros(tau_max)
    cmndf[0] = 1
    for tau in range(tau_min, tau_max):
        if np.sum(diff[:tau]) > 0:
            cmndf[tau] = diff[tau] / (np.sum(diff[:tau]) / tau)
        else:
            cmndf[tau] = 1

    threshold = 0.1
    tau = tau_min
    while tau < tau_max - 1:
        if cmndf[tau] < threshold:
            while (tau + 1 < tau_max - 1 and cmndf[tau + 1] < cmndf[tau]):
                tau += 1
            break
        tau += 1

    if tau >= tau_max - 1:
        return 0

    if tau > 0 and tau < tau_max - 1:
        alpha = cmndf[tau - 1]
        beta = cmndf[tau]
        gamma = cmndf[tau + 1]
        tau = tau + (alpha - gamma) / (2 * (alpha - 2 * beta + gamma))

    if tau == 0:
        return 0

    frequency = sample_rate / tau
    return frequency


def detect_cello_note(data):
    volume = calculate_volume(data)
    if volume < 30:
        return None, 0, 0

    freq_yin = yin_pitch_detection(data, RATE, 60, 600)
    if freq_yin > 0 and 60 <= freq_yin <= 600:
        note, cents, diff = find_closest_note(freq_yin)
        if note:
            return note, cents, freq_yin

    return None, 0, 0


def draw_bass_clef(surface, x, y, scale=1.0):
    """Draw bass clef symbol"""
    # Main circle of bass clef
    center_y = y + 30 * scale
    pygame.draw.circle(surface, TEXT_COLOR, (int(x + 15 * scale), int(center_y)), int(18 * scale), 3)

    # Inner small circle
    pygame.draw.circle(surface, TEXT_COLOR, (int(x + 15 * scale), int(center_y)), int(8 * scale), 3)

    # Two dots on the right
    dot_x = x + 45 * scale
    pygame.draw.circle(surface, TEXT_COLOR, (int(dot_x), int(y + 15 * scale)), int(4 * scale))
    pygame.draw.circle(surface, TEXT_COLOR, (int(dot_x), int(y + 30 * scale)), int(4 * scale))


def draw_staff_with_note(screen, note_name, x, y, width):
    """Draw staff and note position (Bass Clef)"""
    # Title
    title = subtitle_font.render("Staff Position (Bass Clef)", True, ACCENT)
    screen.blit(title, (x, y - 35))

    # Draw staff
    staff_spacing = 15
    staff_y_start = y + 60

    # Draw five lines
    for i in range(5):
        line_y = staff_y_start + i * staff_spacing
        pygame.draw.line(screen, STAFF_LINE_COLOR, (x, line_y), (x + width, line_y), 2)

    # Draw bass clef
    draw_bass_clef(screen, x + 10, staff_y_start - 5, 1.0)

    # If note detected, draw note position
    if note_name and note_name in CELLO_NOTES:
        info = CELLO_NOTES[note_name]

        # Calculate note Y position on staff
        note_y = staff_y_start + (8 - info['staff_pos']) * (staff_spacing / 2)
        note_x = x + width // 2

        # Draw ledger lines below (if needed)
        if info['staff_pos'] < 0:
            num_ledger_lines = int((-info['staff_pos'] + 1) / 2)
            for i in range(1, num_ledger_lines + 1):
                ledger_y = staff_y_start + 4 * staff_spacing + i * staff_spacing
                pygame.draw.line(screen, STAFF_LINE_COLOR,
                                 (note_x - 20, ledger_y), (note_x + 20, ledger_y), 2)

        # Draw ledger lines above (if needed)
        if info['staff_pos'] > 8:
            num_ledger_lines = int((info['staff_pos'] - 8 + 1) / 2)
            for i in range(1, num_ledger_lines + 1):
                ledger_y = staff_y_start - i * staff_spacing
                pygame.draw.line(screen, STAFF_LINE_COLOR,
                                 (note_x - 20, ledger_y), (note_x + 20, ledger_y), 2)

        # Draw note (filled ellipse)
        pygame.draw.ellipse(screen, NOTE_COLOR,
                            (note_x - 12, note_y - 10, 24, 20))

        # Note name label
        note_label = font.render(note_name, True, NOTE_COLOR)
        screen.blit(note_label, (note_x + 30, note_y - 12))


def draw_finger_position(screen, note_name, x, y):
    """Draw finger position on cello"""


    if note_name and note_name in CELLO_NOTES:
        info = CELLO_NOTES[note_name]

        # Adjusted box with more space
        box_rect = pygame.Rect(x, y, 600, 380)
        pygame.draw.rect(screen, (240, 240, 250), box_rect, border_radius=10)
        pygame.draw.rect(screen, ACCENT, box_rect, 3, border_radius=10)

        y_offset = y + 25

        # String section
        string_label = font.render("String:", True, TEXT_COLOR)
        screen.blit(string_label, (x + 30, y_offset))

        string_color = STRING_COLORS[info['string']]
        string_text = pygame.font.SysFont("arial", 34, bold=True).render(
            info['string_name'], True, string_color)
        screen.blit(string_text, (x + 30, y_offset + 35))

        # Finger section
        y_offset += 105
        finger_label = font.render("Finger Position:", True, TEXT_COLOR)
        screen.blit(finger_label, (x + 30, y_offset))

        finger_text = pygame.font.SysFont("arial", 38, bold=True).render(
            info['finger'], True, NOTE_COLOR)
        screen.blit(finger_text, (x + 30, y_offset + 35))

        # Explanation for low/high/open
        y_offset += 85
        if '(low)' in info['finger']:
            hint = small_font.render("'low' = closer to scroll, lower pitch", True, (100, 100, 100))
            screen.blit(hint, (x + 30, y_offset))
        elif '(high)' in info['finger']:
            hint = small_font.render("'high' = closer to bridge, higher pitch", True, (100, 100, 100))
            screen.blit(hint, (x + 30, y_offset))
        elif '0' in info['finger']:
            hint = small_font.render("Open string - no finger pressed", True, (100, 100, 100))
            screen.blit(hint, (x + 30, y_offset))

        y_offset += 25

        # Position section
        y_offset += 20
        position_label = font.render("Position:", True, TEXT_COLOR)
        screen.blit(position_label, (x + 30, y_offset))

        position_text = font.render(info['position'], True, ACCENT)
        screen.blit(position_text, (x + 170, y_offset))

        # Description
        y_offset += 45
        desc_text = small_font.render(info['description'], True, (80, 80, 80))
        screen.blit(desc_text, (x + 30, y_offset))


def draw_tuning_meter(screen, cents, x, y, width):
    """Draw tuning accuracy meter"""
    meter_rect = pygame.Rect(x, y, width, 60)
    pygame.draw.rect(screen, (240, 240, 240), meter_rect, border_radius=8)

    center_x = x + width // 2
    pygame.draw.line(screen, (0, 150, 0), (center_x, y + 5), (center_x, y + 55), 3)

    # Scale marks
    for i in range(-50, 51, 10):
        mark_x = center_x + i * width // 100
        mark_height = 15 if i % 20 == 0 else 10
        pygame.draw.line(screen, (150, 150, 150),
                         (mark_x, y + 60 - mark_height), (mark_x, y + 60), 2)

        if i % 20 == 0:
            label = tiny_font.render(str(i), True, TEXT_COLOR)
            screen.blit(label, (mark_x - 8, y + 5))

    # Pointer
    if abs(cents) < 100:
        pointer_x = center_x + cents * width // 100

        if abs(cents) <= 10:
            pointer_color = (0, 200, 0)
            status = "Perfect!"
        elif abs(cents) <= 30:
            pointer_color = (200, 200, 0)
            status = "Good"
        else:
            pointer_color = (200, 0, 0)
            status = "Adjust"

        points = [(pointer_x, y + 55), (pointer_x - 10, y + 30), (pointer_x + 10, y + 30)]
        pygame.draw.polygon(screen, pointer_color, points)

        # Status text
        status_text = small_font.render(f"{cents:+.1f} cents - {status}", True, pointer_color)
        screen.blit(status_text, (center_x - status_text.get_width() // 2, y + 65))


def main():
    clock = pygame.time.Clock()
    running = True
    current_note = None
    cents = 0
    frequency = 0

    print("Cello Tuning System")
    print("Complete chromatic scale included")

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        try:
            data = np.frombuffer(stream.read(CHUNK, exception_on_overflow=False), dtype=np.int16)
            data = data.astype(np.float32)
            note_name, cents_detected, frequency_detected = detect_cello_note(data)

            if note_name:
                current_note = note_name
                cents = cents_detected
                frequency = frequency_detected

        except Exception as e:
            print(f"Error: {e}")

        # Draw interface
        screen.fill(BACKGROUND)

        # Title
        title = title_font.render("Cello Tuning System", True, ACCENT)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 20))

        subtitle = small_font.render("Complete chromatic scale - includes sharps (#)", True, TEXT_COLOR)
        screen.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 70))

        # Current note display
        if current_note:
            note_display = note_font.render(current_note, True, NOTE_COLOR)
            screen.blit(note_display, (WIDTH // 2 - note_display.get_width() // 2, 100))

            freq_display = font.render(f"{frequency:.2f} Hz", True, TEXT_COLOR)
            screen.blit(freq_display, (WIDTH // 2 - freq_display.get_width() // 2, 200))

            # Tuning meter
            draw_tuning_meter(screen, cents, 350, 260, 700)

            # Two main panels - adjusted positions
            draw_staff_with_note(screen, current_note, 50, 360, 600)
            draw_finger_position(screen, current_note, 720, 360)

        else:
            hint = pygame.font.SysFont("arial", 42).render("Please play the cello", True, INACTIVE_COLOR)
            screen.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 200))

            # Open strings reference
            ref_title = subtitle_font.render("Four Open Strings:", True, ACCENT)
            screen.blit(ref_title, (100, 360))

            strings_ref = [
                ("C String (4th)", "C2 - 65.41 Hz", STRING_COLORS['C']),
                ("G String (3rd)", "G2 - 98.00 Hz", STRING_COLORS['G']),
                ("D String (2nd)", "D3 - 146.83 Hz", STRING_COLORS['D']),
                ("A String (1st)", "A3 - 220.00 Hz", STRING_COLORS['A']),
            ]

            for i, (name, freq_str, color) in enumerate(strings_ref):
                y_pos = 410 + i * 70
                pygame.draw.rect(screen, color, (110, y_pos, 35, 35), border_radius=5)
                name_text = font.render(name, True, color)
                screen.blit(name_text, (160, y_pos + 3))
                freq_text = small_font.render(freq_str, True, TEXT_COLOR)
                screen.blit(freq_text, (160, y_pos + 30))

        # Instructions - moved right to avoid overlap
        instructions = [
            "Finger Guide:",
            "• '0' = Open string (no finger)",
            "• '1', '2', '3' = 1st, 2nd, 3rd finger",
            "• 'low' = finger closer to scroll",
            "• 'high' = finger closer to bridge",
            ""

        ]

        y_pos = 400
        for i, line in enumerate(instructions):
            if line.startswith("Finger"):
                color = ACCENT
                font_use = font
            else:
                color = TEXT_COLOR
                font_use = small_font

            text = font_use.render(line, True, color)
            screen.blit(text, (1000, y_pos + i * 26))

        # Status bar
        status = f"{'Detecting: ' + current_note if current_note else 'Waiting...'} | Press ESC to exit"
        status_text = small_font.render(status, True, ACCENT)
        screen.blit(status_text, (WIDTH // 2 - status_text.get_width() // 2, HEIGHT - 30))

        pygame.display.flip()
        clock.tick(20)

    stream.stop_stream()
    stream.close()
    p.terminate()
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()