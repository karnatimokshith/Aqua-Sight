"""
Read the generated PPTX and print full structured breakdown of all 13 slides.
"""
import os
from pptx import Presentation

pptx_path = r"C:\Users\chait\IDV Project\50_Percent_Project_Presentation.pptx"
prs = Presentation(pptx_path)

print(f"Total Slides: {len(prs.slides)}\n")

for i, slide in enumerate(prs.slides, 1):
    print("=" * 80)
    print(f"SLIDE {i}")
    print("=" * 80)
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                text = p.text.strip()
                if text:
                    print(f"  {text}")
        elif shape.has_table:
            table = shape.table
            print("  [TABLE]")
            for row in table.rows:
                row_text = " | ".join(cell.text.strip().replace('\n', ' ') for cell in row.cells)
                print(f"    {row_text}")
    if slide.has_notes_slide and slide.notes_slide.notes_text_frame:
        notes = slide.notes_slide.notes_text_frame.text.strip()
        if notes:
            print(f"\n  [SPEAKER NOTES]:\n    {notes}")
    print()
