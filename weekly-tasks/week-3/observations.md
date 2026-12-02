# What the record can and cannot show

I clicked my own drawing 30 times and exported the log, then ran `analyse-log.py` on it.

## What it shows

- 30 rows, from 14:12:05 to 14:21:08 on 5 November 2026 — just under nine minutes.
- The face is clicked most: 14 of 30. The tree 6, the house 4, the sun 3, the background 3.
- 19 of 30 clicks land inside the central quarter of the image. That is where the face and the left house are, which is also where I was looking.

## What it cannot show

- **Why** I clicked. The log has a part, two coordinates and a time. It does not know whether I was checking the drawing, showing it to someone, or clicking by accident.
- **What I saw.** Coordinates are relative to the image, not to what was on screen at that moment. A click at the same position on a phone and on a laptop is not the same physical gesture.
- **Whether the four regions are mine.** The boundaries are boxes I drew over the image with percentage values. They are a decision I made, not a property of the drawing.

## The one thing I changed after looking

My first version recorded only `x`, `y` and `time`. Looking at the table, I could not tell which part of the drawing a click belonged to without opening the image and measuring. Adding `part` as a label made the table readable, but it also added an interpretation that the raw coordinates did not contain. That is the trade: a readable record is an edited record.
