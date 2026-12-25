# -*- coding: utf-8 -*-
"""Offscreen smoke test: launch main window (empty + with image), exercise core ops."""
import os
import sys

os.environ.setdefault('QT_QPA_PLATFORM', 'offscreen')

from PySide6.QtWidgets import QApplication

import handyview.handyviewer as hv_mod

app = QApplication(sys.argv)
hv_mod.app = app  # create_new_window() references the module-global `app`

# 1) launch with no path (empty window)
win = hv_mod.create_new_window()
app.processEvents()
print('[OK] empty window created')

# 2) launch with a real image
img = os.path.abspath('assets/screenshot.png')
win2 = hv_mod.create_new_window(img)
app.processEvents()
print('[OK] window with image created; path =', win2.center_canvas.canvas.img_path)

canvas = win2.center_canvas.canvas

# 3) navigate / zoom / bg toggle / auto zoom
canvas.dir_browse(1)
app.processEvents()
print('[OK] dir_browse(+1) ->', canvas.img_path)
canvas.dir_browse(-1)
app.processEvents()
print('[OK] dir_browse(-1) ->', canvas.img_path)
canvas.qviews[0].zoom_in()
canvas.qviews[0].zoom_out()
app.processEvents()
print('[OK] zoom in/out')
canvas.toggle_bg_color()
canvas.toggle_bg_color()
app.processEvents()
print('[OK] toggle bg')
canvas.auto_zoom()
app.processEvents()
print('[OK] auto_zoom, target width =', canvas.target_zoom_width)

# 4) switch all tabs (crop + video widgets construct their own scenes)
for i in range(3):
    win2.center_canvas.tabs.setCurrentIndex(i)
    app.processEvents()
print('[OK] all tabs switched')

# 5) crop tab widget exists
crop = win2.center_canvas.canvas_crop
assert crop is not None
print('[OK] crop canvas exists')

# 6) instruction text
from handyview.instruction_text import instruct_text, instruct_text_cn
assert len(instruct_text) > 100 and len(instruct_text_cn) > 100
print('[OK] instruction text, chars =', len(instruct_text))

# 7) compare canvas construction (2 views)
win2.hvdb.interval = 1
cmp_canvas = type(canvas)(win2, win2.hvdb, num_view=2)
app.processEvents()
cmp_canvas.show_image()
app.processEvents()
print('[OK] compare canvas (2 views) rendered')

print('SMOKE TEST PASSED')
