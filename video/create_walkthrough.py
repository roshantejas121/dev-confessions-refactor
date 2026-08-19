from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path('/home/ubuntu/dev-confessions-refactor/video/frames')
OUT.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080

FONT_DIR = '/usr/share/fonts/truetype/dejavu'
REG = ImageFont.truetype(f'{FONT_DIR}/DejaVuSans.ttf', 30)
SMALL = ImageFont.truetype(f'{FONT_DIR}/DejaVuSans.ttf', 24)
TITLE = ImageFont.truetype(f'{FONT_DIR}/DejaVuSans-Bold.ttf', 54)
SUBTITLE = ImageFont.truetype(f'{FONT_DIR}/DejaVuSans.ttf', 32)
MONO = ImageFont.truetype(f'{FONT_DIR}/DejaVuSansMono.ttf', 23)
MONO_SMALL = ImageFont.truetype(f'{FONT_DIR}/DejaVuSansMono.ttf', 19)
BOLD = ImageFont.truetype(f'{FONT_DIR}/DejaVuSans-Bold.ttf', 30)

BG = '#0b1020'
PANEL = '#151d33'
PANEL_ALT = '#111827'
TEXT = '#e5e7eb'
MUTED = '#9ca3af'
ACCENT = '#67e8f9'
GREEN = '#86efac'
ORANGE = '#fdba74'
RED = '#fca5a5'


def wrap(draw, text, font, max_width):
    words = text.split()
    lines, current = [], ''
    for word in words:
        candidate = f'{current} {word}'.strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def text_block(draw, xy, text, font, fill=TEXT, max_width=620, line_gap=10):
    x, y = xy
    for line in wrap(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + line_gap
    return y


def code_block(draw, box, lines, accent_color):
    x, y, w, h = box
    right = x + w
    bottom = y + h
    draw.rounded_rectangle((x, y, right, bottom), radius=18, fill=PANEL_ALT, outline='#26334d', width=2)
    draw.rectangle((x, y, right, y + 58), fill='#1f2a44')
    draw.ellipse((x + 22, y + 20, x + 34, y + 32), fill=RED)
    draw.ellipse((x + 44, y + 20, x + 56, y + 32), fill=ORANGE)
    draw.ellipse((x + 66, y + 20, x + 78, y + 32), fill=GREEN)
    cursor_y = y + 78
    for line in lines:
        draw.text((x + 26, cursor_y), line, font=MONO_SMALL, fill=accent_color if line.startswith('//') else TEXT)
        cursor_y += 28
        if cursor_y > bottom - 28:
            break


def base(slide_no, title, subtitle):
    image = Image.new('RGB', (W, H), BG)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, W, 9), fill=ACCENT)
    draw.text((70, 48), 'DEV CONFESSIONS  /  REFACTOR WALKTHROUGH', font=SMALL, fill=ACCENT)
    draw.text((70, 90), title, font=TITLE, fill=TEXT)
    draw.text((70, 165), subtitle, font=SUBTITLE, fill=MUTED)
    draw.text((1770, 58), f'{slide_no:02d} / 07', font=SMALL, fill=MUTED)
    return image, draw


def footer(draw, explanation):
    draw.rounded_rectangle((70, 935, 1850, 1020), radius=16, fill='#102238', outline='#23405a', width=2)
    draw.text((100, 960), 'WHY IT MATTERS', font=BOLD, fill=ACCENT)
    text_block(draw, (390, 958), explanation, SMALL, fill=TEXT, max_width=1400, line_gap=4)


def save(image, index):
    image.save(OUT / f'frame_{index:02d}.png')

# 1: introduction
image, draw = base(1, 'From one 117-line file to a testable MVC API', 'A concise, captioned code review of the completed refactor')
draw.rounded_rectangle((70, 270, 590, 850), radius=22, fill=PANEL, outline='#2c405a', width=2)
draw.ellipse((235, 340, 425, 530), fill='#27364f', outline=ACCENT, width=4)
draw.rounded_rectangle((195, 535, 465, 730), radius=35, fill='#27364f', outline=ACCENT, width=4)
draw.text((140, 775), 'Presenter: Manus AI', font=BOLD, fill=TEXT)
text_block(draw, (700, 300), 'The starter app worked, but app.js mixed routes, validation, persistence, formatting, logging, configuration, and startup. This walkthrough highlights three decisions that made the code easier to understand and verify.', REG, max_width=1050)
footer(draw, 'The refactor keeps the existing endpoint paths and response contracts while reducing the number of responsibilities in each file.')
save(image, 1)

# 2: decision one
image, draw = base(2, 'Decision 1 — replace the monolithic dispatcher', 'One route, one controller, one business responsibility')
code_block(draw, (70, 260, 825, 560), [
    'function handleAll(req, res, mode) {', "  if (mode === 'create') {", '    // validation + write + response', '  } else if (mode === \'getAll\') {', '    // sorting + response', '  } else if (mode === \'del\') {', '    // auth + delete + response', '  }', '}', "app.post('/api/v1/confessions',", "  (req, res) => handleAll(req, res, 'create'))"], RED)
code_block(draw, (1025, 260, 825, 560), [
    "router.post('/confessions',", '  controller.createConfession)', '', 'function createConfession(req, res) {', '  const validation =', '    service.validateConfessionInput(req.body)', '  const saved = service.saveConfession(req.body)', '  return res.status(201).json(', '    formatConfessionResponse(saved))', '}'], GREEN)
footer(draw, 'Named controllers expose intent at the route boundary. Services can be tested independently because business rules no longer depend on Express response objects.')
save(image, 2)

# 3: decision two
image, draw = base(3, 'Decision 2 — move runtime settings to the environment', 'Configuration changes without source-code edits')
code_block(draw, (70, 260, 825, 560), [
    "const DELETE_TOKEN = 'supersecret123'", 'app.listen(3000, () => {', "  console.log('running on 3000')", '})', '', '// repeated values become', '// hidden operational dependencies'], RED)
code_block(draw, (1025, 260, 825, 560), [
    '// config/env.js', "dotenv.config({ path: '.env' })", '', 'const port = Number(process.env.PORT || 3000)', "const deleteToken = process.env.DELETE_TOKEN", "const apiBasePath = process.env.API_BASE_PATH", '', '// .env.example documents the contract'], GREEN)
footer(draw, 'Environment-backed configuration keeps secrets and deployment-specific values out of business logic. The example file documents exactly what a deployment must provide.')
save(image, 3)

# 4: decision three
image, draw = base(4, 'Decision 3 — replace vague names with domain language', 'Every variable should explain what it contains')
code_block(draw, (70, 260, 825, 560), [
    'var d = req.body', 'var r = req.params', 'let arr = confessions.sort(...)', 'var res2 = confessions.splice(...)', 'var x = 0', '', '// readers infer meaning', '// from surrounding branches'], RED)
code_block(draw, (1025, 260, 825, 560), [
    'const confessionData = req.body', 'const confessionId = Number.parseInt(', '  req.params.id, 10)', 'const sortedConfessions = [...confessions]', 'const deletedConfession = deleteConfession(', '  confessionId)', 'let nextConfessionId = 1'], GREEN)
footer(draw, 'Descriptive names reduce the mental lookup cost of maintenance. CHANGES.md records each rename and the reason, so the decision is reviewable later.')
save(image, 4)

# 5: architecture
image, draw = base(5, 'The resulting MVC structure', 'Thin transport layer, focused business layer')
for x, label, detail, color in [(110, 'routes/', 'HTTP method + path\nonly', ACCENT), (700, 'controllers/', 'request extraction\nresponse handling', GREEN), (1290, 'services/', 'validation +\nbusiness rules', ORANGE)]:
    draw.rounded_rectangle((x, 350, x + 420, 650), radius=22, fill=PANEL, outline=color, width=3)
    draw.text((x + 45, 410), label, font=TITLE, fill=color)
    draw.multiline_text((x + 45, 520), detail, font=SUBTITLE, fill=TEXT, spacing=12)
    if x < 1290:
        draw.line((x + 420, 500, x + 585, 500), fill=ACCENT, width=5)
        draw.polygon([(x + 585, 500), (x + 560, 485), (x + 560, 515)], fill=ACCENT)
footer(draw, 'Each layer has one reason to change. The application entry point composes these pieces, while server.js owns the side effect of opening a port.')
save(image, 5)

# 6: verification
image, draw = base(6, 'Verification — behavior was checked, not assumed', 'The regression suite exercises every original endpoint')
checks = [
    ('POST /api/v1/confessions', 'create + validation', GREEN),
    ('GET /api/v1/confessions', 'list + count', GREEN),
    ('GET /api/v1/confessions/:id', 'lookup + 404', GREEN),
    ('GET /api/v1/confessions/category/:category', 'filter + invalid category', GREEN),
    ('DELETE /api/v1/confessions/:id', 'token + deletion', GREEN),
]
for idx, (endpoint, detail, color) in enumerate(checks):
    y = 255 + idx * 112
    draw.rounded_rectangle((180, y, 1740, y + 78), radius=16, fill=PANEL, outline='#2c405a', width=2)
    draw.text((220, y + 18), 'PASS', font=BOLD, fill=color)
    draw.text((390, y + 18), endpoint, font=MONO, fill=TEXT)
    draw.text((1280, y + 20), detail, font=SMALL, fill=MUTED)
footer(draw, 'npm test completed with 5 passing tests and 0 failures. The API was also started through npm start and the public list endpoint returned HTTP 200.')
save(image, 6)

# 7: close
image, draw = base(7, 'Submission package', 'Audit first. Refactor deliberately. Document every decision.')
draw.rounded_rectangle((140, 280, 1780, 790), radius=24, fill=PANEL, outline='#2c405a', width=2)
items = [
    ('AUDIT.md', 'pre-refactor problem inventory'),
    ('CHANGES.md', 'rename and function-split paper trail'),
    ('README.md', 'API usage, structure, tests, live URL'),
    ('test/api.test.js', 'endpoint regression coverage'),
]
for idx, (name, detail) in enumerate(items):
    y = 340 + idx * 100
    draw.text((230, y), name, font=BOLD, fill=ACCENT)
    draw.text((700, y + 3), detail, font=REG, fill=TEXT)
text_block(draw, (230, 760), 'The code is now easier to navigate, safer to configure, and easier to change without breaking existing behavior.', SUBTITLE, fill=GREEN, max_width=1400)
footer(draw, 'Repository, pull request, and video links are included with the final submission.')
save(image, 7)
