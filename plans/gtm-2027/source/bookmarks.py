# Adds bookmarks (the PDF sidebar outline) and document info to the rendered PDFs.  Run after render.cjs.
import json, os, fitz
B = json.load(open('bookmarks.json'))
for key, pdf, title in [('founder', '../SEEAKK-Sales-Plan-2027-for-Founder.pdf', 'SEEAKK sales and marketing plan 2027'),
                        ('daily', '../SEEAKK-January-Daily-Plan.pdf', 'SEEAKK January daily plan')]:
    d = fitz.open(pdf)
    toc = B[key]
    # a level-2 entry needs a level-1 parent above it; days follow their week page
    d.set_toc(toc)
    d.set_metadata({'title': title, 'author': 'SEEAKK', 'subject': 'Planning targets, not forecasts'})
    tmp = pdf + '.tmp'
    d.save(tmp, garbage=3, deflate=True); d.close(); os.replace(tmp, pdf)
    print(pdf, 'bookmarks', len(toc))
